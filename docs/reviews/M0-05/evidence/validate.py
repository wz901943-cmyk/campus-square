"""Read-only design validation. Does not execute an application permission engine."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, copy, hashlib, importlib.util, json, re, subprocess, sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
EV = ROOT / 'docs/reviews/M0-05/evidence'
BASE = '758589ed7768f93ccbc4390f3a613bd97bb108ef'
ACTIVE = {'AGENTS.md','PROJECT_CONTEXT.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
PREFIX = 'docs/reviews/M0-05/'

def need(ok, message):
    if not ok:
        raise ValueError(message)

def read(name):
    return json.loads((EV / name).read_text('utf-8'))

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)

def validate_sources(data):
    ids = [s['id'] for s in data['sources']]
    need(len(ids) == len(set(ids)), 'Duplicate source ID')
    for item in data['sources']:
        path = (ROOT / item['path']).resolve()
        need(path.is_relative_to(ROOT) and path.is_file(), 'Source outside repository or absent')
        raw = path.read_bytes()
        need(hashlib.sha256(raw).hexdigest() == item['raw_sha256'], 'Source raw hash differs: ' + item['id'])
        lines = raw.decode('utf-8-sig').splitlines()
        start, end = item['line_start'], item['line_end']
        need(1 <= start <= end <= len(lines), 'Invalid source span')
        need('\n'.join(lines[start-1:end]) == item['excerpt'], 'Source excerpt differs: ' + item['id'])
    return set(ids)

def validate_policy(data, source_ids):
    roles = [r['id'] for r in data['roles']]
    need(len(roles) == 14 and len(set(roles)) == 14, 'Role inventory differs')
    need(all(r['assigned_persons'] is None for r in data['roles']), 'Actual persons invented')
    rows = data['rules']
    need([r['id'] for r in rows] == [f'PM-{i:02}' for i in range(1,41)], 'Rule missing, duplicated or reordered')
    for row in rows:
        for field in ['action','resource','actors','conditions','permitted_fields','audit_expectation','source_ids','nature']:
            need(bool(row[field]), 'Missing rule contract field: ' + row['id'] + ':' + field)
        need(set(row['actors']) <= set(roles), 'Unknown actor')
        need(set(row['source_ids']) <= source_ids, 'Unsupported source reference')
        need(row['decision'] in {'conditional','deny','pending','out_of_v1'}, 'Unknown decision')
        need(row['runtime_validation'] == 'not_run', 'Design rule marked runtime-passed')
    indexed = {r['id']:r for r in rows}
    for key in ['PM-04','PM-06','PM-17','PM-18','PM-31','PM-36']:
        need(indexed[key]['decision'] == 'deny', 'Sensitive or unverified refusal weakened: '+key)
    for key in ['PM-02','PM-21','PM-32','PM-35']:
        need(indexed[key]['decision'] == 'pending', 'Unapproved branch opened: '+key)
    need(indexed['PM-40']['decision'] == 'out_of_v1', 'P2 introduced in V1')
    need('不能单独授权' in data['role_semantics'] and len(data['global_guards']) >= 5, 'Context relations became independent roles')
    anon = data['anonymity']
    need(anon['public_stability_scope'] == 'post' and anon['private_stability_scope'] == 'conversation', 'Anonymity stability scope enlarged')
    for key in ['cross_post_linkable_id','cross_conversation_linkable_id','public_real_owner_fields','identity_reveal_feature_added']:
        need(anon[key] is False, 'Anonymity boundary weakened: '+key)
    sensitive = data['sensitive_operations']
    need(sensitive['ordinary_role_implies_sensitive_access'] is False, 'Ordinary role granted sensitive access')
    need(sensitive['case_approver'] is None and sensitive['case_reviewer'] is None and sensitive['actual_grantees'] is None, 'Sensitive persons invented')
    need(sensitive['unconfigured_access'] == 'deny' and not sensitive['self_approval_allowed'] and not sensitive['approved_new_permissions'], 'Sensitive gate opened')
    need(data['candidate_session_parameters_frozen'] is False, 'Candidate session values frozen without policy review')
    return indexed

def validate_scenarios(data, rules):
    rows = data['scenarios']
    need(len(rows) == data['total'] == 67, 'Scenario denominator differs')
    need([r['id'] for r in rows] == [f'PS-{i:03}' for i in range(1,68)], 'Scenario ID gap or duplicate')
    need(set(r['rule_id'] for r in rows) == set(rules), 'Rule not covered by written walkthrough')
    need(data['runtime_tests'] == 'not_run', 'Written scenarios marked executed')
    for row in rows:
        need(row['rule_id'] in rules, 'Scenario references absent rule')
        need(row['expected_decision'] in {'conditional','deny','pending','out_of_v1'}, 'Unknown scenario decision')
        need(all(row[k] for k in ['scenario','input_state','expected_visible_result','expected_audit']), 'Incomplete scenario')
        need(row['runtime_test'] == 'not_run' and row['assistant_review'] == 'reviewed', 'Walkthrough/runtime status conflated')
        need(row['review_method'] == 'source_bound_document_walkthrough', 'Incorrect walkthrough methodology')

def negative_probes(policy, source, scenarios):
    """Mutate in-memory design evidence only; demonstrate drift guards, not API behavior."""
    probes = []
    def reject(name, target, mutate, validate):
        candidate = copy.deepcopy(target)
        mutate(candidate)
        try:
            validate(candidate)
        except (ValueError, KeyError):
            probes.append({'name':name,'rejected':True})
        else:
            probes.append({'name':name,'rejected':False})
    srcids = {s['id'] for s in source['sources']}
    policy_check = lambda x: validate_policy(x, srcids)
    reject('superadmin_sensitive_grant', policy, lambda p:p['rules'][30].update(decision='conditional'), policy_check)
    reject('unverified_write_opened', policy, lambda p:p['rules'][3].update(decision='conditional'), policy_check)
    reject('unapproved_anonymous_trace_opened', policy, lambda p:p['rules'][31].update(decision='conditional'), policy_check)
    reject('global_anonymous_identifier', policy, lambda p:p['anonymity'].update(public_stability_scope='global_user'), policy_check)
    reject('invented_sensitive_approver', policy, lambda p:p['sensitive_operations'].update(case_approver='synthetic_unapproved_person'), policy_check)
    reject('unknown_source_reference', policy, lambda p:p['rules'][0]['source_ids'].append('D101'), policy_check)
    reject('candidate_session_policy_self_frozen', policy, lambda p:p.update(candidate_session_parameters_frozen=True), policy_check)
    reject('source_excerpt_fabricated', source, lambda p:p['sources'][0].update(excerpt='synthetic_changed_excerpt'), validate_sources)
    reject('source_byte_hash_drift', source, lambda p:p['sources'][0].update(raw_sha256='0'*64), validate_sources)
    reject('orphaned_scenario_rule', scenarios, lambda p:p['scenarios'][0].update(rule_id='PM-99'), lambda p:validate_scenarios(p, {r['id']:r for r in policy['rules']}))
    reject('walkthrough_claimed_runtime_pass', scenarios, lambda p:p['scenarios'][0].update(runtime_test='passed'), lambda p:validate_scenarios(p, {r['id']:r for r in policy['rules']}))
    need(all(p['rejected'] for p in probes), 'Drift guard failed to reject a negative probe')
    return {'negative_probes':len(probes),'cases':probes,'scope':'in-memory documentation evidence mutations; no runtime security tests'}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    out = args.output.resolve()
    if out.is_relative_to(ROOT):
        need(out.parent == EV and out.name in {'validation_preacceptance.json','validation_results.json'}, 'Refuse unexpected repository write')
    spec = importlib.util.spec_from_file_location('original_m001_checks', ROOT/'scripts/check_m0_01.py')
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    base = old.git_tree(ROOT, BASE)
    files = sorted(x.decode('utf-8') for x in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if x)
    results = []
    def check(name, fn):
        try:
            details = fn() or {}
            if isinstance(details, dict) and 'passed' in details:
                need(details['passed'], 'Original read-only check failed: ' + str(details.get('errors')))
            results.append({'name':name,'status':'passed','details':details})
        except Exception as exc:
            results.append({'name':name,'status':'failed','error':str(exc)})

    def scope():
        changed = []
        for name, item in base.items():
            need((ROOT/name).is_file(), 'Baseline file deleted: '+name)
            raw = (ROOT/name).read_bytes()
            if raw != item['raw']:
                changed.append(name)
                need(name in ACTIVE, 'Frozen baseline modified: '+name)
                if name != 'CHATGPT_KNOWLEDGE_PACK.md':
                    need(raw.endswith(item['raw']), 'Old active body rewritten: '+name)
        need(set(changed) == ACTIVE, 'Unexpected old-file change set')
        new = sorted(set(files)-set(base))
        need(all(n.startswith(PREFIX) and Path(n).suffix in {'.md','.json','.py'} for n in new), 'New file outside design evidence scope')
        return {'baseline_files':len(base),'unchanged_baseline_files':len(base)-len(changed),'changed_active_files':changed,'new_files':new,'old_active_bodies_byte_preserved':5}
    check('scope_original_artifacts_and_historical_bytes',scope)

    source, policy, scenarios = read('source_register.json'), read('policy_register.json'), read('scenario_register.json')
    check('source_exact_spans_and_raw_hashes', lambda:{'sources':len(validate_sources(source))})
    def policy_group():
        indexed = validate_policy(policy, {s['id'] for s in source['sources']})
        validate_scenarios(scenarios, indexed)
        return {'roles':len(policy['roles']),'rules':len(indexed),'written_scenarios':len(scenarios['scenarios']),'runtime_tests':'not_run'}
    check('matrix_roles_anonymity_sensitive_guards_and_scenarios',policy_group)

    def table_consistency():
        matrix = (ROOT/PREFIX/'IDENTITY_AND_PERMISSION_MATRIX.md').read_text('utf-8')
        scene = (ROOT/PREFIX/'SCENARIO_REVIEW.md').read_text('utf-8')
        trace = (ROOT/PREFIX/'SOURCE_TRACEABILITY.md').read_text('utf-8')
        for r in policy['rules']:
            line = next((l for l in matrix.splitlines() if l.startswith('| '+r['id']+' |')), '')
            need(all(str(r[f]) in line for f in ['action','resource','decision','conditions','permitted_fields','audit_expectation']), 'Matrix prose/evidence differs: '+r['id'])
            need(all(s in line for s in r['source_ids']), 'Matrix source missing')
        for c in scenarios['scenarios']:
            line = next((l for l in scene.splitlines() if l.startswith('| '+c['id']+' ')), '')
            need(all(c[f] in line for f in ['rule_id','scenario','input_state','expected_decision','expected_visible_result','expected_audit']), 'Scenario prose/evidence differs: '+c['id'])
        for s in source['sources']:
            line = next((l for l in trace.splitlines() if l.startswith('| '+s['id']+' |')), '')
            need(hashlib.sha256(s['excerpt'].encode()).hexdigest()[:16] in line, 'Source table digest differs: '+s['id'])
        return {'matrix_rows':40,'scenario_rows':67,'source_table_rows':len(source['sources'])}
    check('readable_tables_match_machine_evidence',table_consistency)
    check('meaningful_document_drift_negative_probes',lambda:negative_probes(policy,source,scenarios))

    def gates():
        pending = json.loads((ROOT/'docs/reviews/CR-APP-001/evidence/reconcile/pending_decisions.json').read_text('utf-8'))
        need(len(pending['decisions']) == 6 and all(x['status']=='pending_user_approval' for x in pending['decisions']), 'APP approval invented')
        need(all(x[k] is None for x in pending['decisions'] for k in ['approved_by','approved_at','approval_evidence']), 'APP approver invented')
        need(len(pending['risk_gates']) == 14 and all(x['status']=='open' for x in pending['risk_gates']), 'Risk gate closed')
        approval = json.loads((ROOT/'docs/reviews/M0-03C/evidence/product_approval.json').read_text('utf-8'))
        need([x['id'] for x in approval['approved_items']] == ['UIC-P01','UIC-P02','UIC-P03'] and all(x['status']=='approved' for x in approval['approved_items']), 'UIC approval reverted')
        manifest = json.loads((ROOT/'docs/design/references/UI_REFERENCE_MANIFEST.json').read_text('utf-8'))
        need(len(manifest['assets']) == 36 and all(x['confirmation_status']=='user_confirmed_final' for x in manifest['assets']), 'Final UI references demoted')
        prior = json.loads((ROOT/'docs/reviews/M0-04/evidence/task_record.json').read_text('utf-8'))
        need(prior['human_acceptance_status']=='not_reviewed', 'M0-04 historical human acceptance rewritten')
        return {'APP_pending':6,'risks_open':14,'UIC_approved':3,'final_reference_images':36,'M004_historical_human_acceptance':'not_reviewed'}
    check('existing_product_platform_and_visual_gates_preserved',gates)

    def statuses():
        task, acc = read('task_record.json'), read('acceptance_record.json')
        need(task['authorization_text']=='好的，你执行下一步吧' and task['acceptance_delegation_text']=='你帮我验收了就行', 'User authorization text differs')
        need(task['base_main']==BASE and task['actual_admin_persons'] is None, 'Baseline/personnel drift')
        need(task['independent_human_acceptance']=='not_reviewed' and task['independent_human_reviewer'] is None, 'Independent human review fabricated')
        need(task['business_implementation']=='not_started' and all(task[k]=='not_run' for k in ['business_tests','device_tests','deployment']), 'Runtime/deployment completion fabricated')
        need(not task['next_task_authorized'] and task['merge_authorization']=='not_inferred_from_task_start_or_acceptance_delegation', 'Downstream/merge approval inferred')
        need(all(acc[k] is False for k in ['independent_human_review','product_decisions_approved','merge_authorized','runtime_or_release_accepted']), 'Delegated design acceptance expanded')
        need(acc['status'] in {'pending','accepted_by_delegated_assistant'}, 'Unknown acceptance')
        if acc['status']=='accepted_by_delegated_assistant':
            need(acc['reviewer']=='Codex assistant' and task['accepted_by']=='Codex assistant', 'Delegation reviewer mislabeled')
            need(task['delegated_acceptance']==acc['status'] and task['assistant_review']=='completed', 'Acceptance/task inconsistent')
            need(acc['recorded_at_utc'] and acc['validation_basis']['all_passed'], 'Acceptance lacks completed validation')
            need(acc['remaining_implementation_gates'] and not acc['blocking_document_findings'], 'Unresolved document blocker accepted')
            prior_path = ROOT / acc['validation_basis']['path']
            need(prior_path.is_file() and hashlib.sha256(prior_path.read_bytes()).hexdigest()==acc['validation_basis']['sha256'], 'Acceptance validation basis changed')
            prior_result = json.loads(prior_path.read_text('utf-8'))
            need(prior_result['all_passed'] and prior_result['passed']==prior_result['total'], 'Acceptance basis was not fully passed')
        return {'delegated_acceptance':acc['status'],'independent_human_review':'not_reviewed','business_tests':'not_run'}
    check('delegated_acceptance_authorization_and_truthful_statuses',statuses)
    def protection():
        obj=read('protected_workspaces.json')
        need(obj['repositories_checked']==14 and obj['original_source_files_checked']==34, 'Protection denominator differs')
        need(obj['content_mtime_HEAD_and_status_unchanged'] and not obj['changed_workspaces'], 'Protected source workspace changed')
        need(obj['before_manifest_sha256']==obj['after_manifest_sha256'], 'Protection manifests differ')
        return {'repositories':14,'tracked_repository_files':obj['tracked_repository_files_checked'],'original_source_files':34,'content_mtime_HEAD_and_status':'unchanged'}
    check('other_workspaces_and_original_source_protection',protection)
    check('repository_json_syntax',lambda:{'json_files':sum(1 for p in files if p.endswith('.json') and json.loads((ROOT/p).read_text('utf-8-sig')) is not None)})
    check('original_18_knowledge_source_bodies_and_hashes',lambda:old.check_knowledge_pack(ROOT))
    check('original_markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed = [n for n in files if n not in base or (ROOT/n).read_bytes()!=base[n]['raw']]
    check('original_secret_and_private_data_patterns',lambda:old.check_sensitive_files(ROOT,changed))
    def git_checks():
        for args in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:
            git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*args)
        git('fsck','--full','--no-dangling')
        return {'diff_check':'passed','fsck':'passed','main_refs_unchanged_by_this_script':True}
    check('git_diff_and_object_integrity',git_checks)
    result = {'task':'M0-05','executed_at_utc':datetime.now(timezone.utc).isoformat(),
              'execution_head':git('rev-parse','HEAD').decode().strip(),
              'worktree_changes_present':bool(git('status','--porcelain')),
              'python':sys.version.split()[0],'platform':sys.platform,'checks':results,
              'passed':sum(c['status']=='passed' for c in results),'total':len(results),
              'all_passed':all(c['status']=='passed' for c in results),
              'limitations':['document validation and source-bound walkthrough only','no API/WS/MFA/file security or business tests executed','no independent human review or release acceptance']}
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'passed':result['passed'],'total':result['total'],'all_passed':result['all_passed'],
                      'failures':[c for c in results if c['status']=='failed'],'output':str(out)},ensure_ascii=False))
    raise SystemExit(0 if result['all_passed'] else 1)

if __name__=='__main__':
    main()
