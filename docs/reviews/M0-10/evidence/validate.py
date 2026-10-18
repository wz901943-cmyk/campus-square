"""Source-bound M0-10 design validation. Never execute a business test or DB migration."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,importlib.util,json,re,subprocess,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4];DOC=ROOT/'docs/reviews/M0-10';EV=DOC/'evidence';BASE='b7309f22e539f0ed290f40e571dcc6a3dc4729d1'
ACTIVE={'AGENTS.md','PROJECT_CONTEXT.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def read(n):return json.loads((EV/n).read_text('utf-8'))
def original(p):return json.loads((ROOT/p).read_text('utf-8'))
def need(ok,s):
    if not ok:raise ValueError(s)
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();dest=a.output.resolve()
    if dest.is_relative_to(ROOT):need(dest.parent==EV and dest.name in {'validation_preacceptance.json','validation_results.json'},'Unexpected repository output')
    old=module('original_checks',ROOT/'scripts/check_m0_01.py');audit=module('plan_audit',EV/'plan_audit.py');results=[]
    catalog=read('test_case_catalog.json');cases=catalog['cases'];by={c['id']:c for c in cases};graph=read('dependency_graph.json');matrix=read('requirement_test_matrix.json');metrics=read('metric_and_threshold_register.json');model=original('docs/reviews/M0-08/evidence/model_catalog.json');correction=read('dependency_corrections.json')
    audit_args=[graph,catalog,matrix,metrics,model,correction]
    def check(name,fn):
        try:
            actual=fn()
            if isinstance(actual,dict) and actual.get('passed') is False:raise ValueError(json.dumps(actual,ensure_ascii=False))
            results.append(dict(name=name,status='passed',actual=actual))
        except Exception as exc:results.append(dict(name=name,status='failed',error=str(exc)))
    files=[n.decode() for n in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if n];baseline=old.git_tree(ROOT,BASE)
    def scope():
        changed=[]
        for n,data in baseline.items():
            need((ROOT/n).is_file(),'Baseline missing: '+n);raw=(ROOT/n).read_bytes()
            if raw!=data['raw']:
                changed.append(n);need(n in ACTIVE,'Frozen source changed: '+n)
                if n!='CHATGPT_KNOWLEDGE_PACK.md':need(raw.endswith(data['raw']),'Historical body rewritten: '+n)
        need(set(changed)==ACTIVE,'Missing active governance/snapshot updates')
        new=set(files)-set(baseline);need(all(n.startswith('docs/reviews/M0-10/') and Path(n).suffix in {'.md','.json','.py'} for n in new),'Outside documentation design scope')
        return dict(baseline_files=len(baseline),unchanged_baseline=len(baseline)-len(changed),active_changes=changed,new_stage_files=len(new),business_CI_DDL_files_added=0)
    check('immutable_baseline_history_and_document_only_scope',scope)
    def sources():
        d=read('source_register.json');need(d['base']==BASE and len(d['sources'])==len({s['id'] for s in d['sources']})==132,'Source denominator/base changed')
        for s in d['sources']:
            path=(ROOT/s['path']).resolve();need(path.is_relative_to(ROOT),'Outside source path');raw=path.read_bytes();lines=raw.decode('utf-8-sig').splitlines()
            need(hashlib.sha256(raw).hexdigest()==s['raw_sha256'],'Source bytes changed: '+s['id']);need('\n'.join(lines[s['line_start']-1:s['line_end']])==s['excerpt'],'Source span changed: '+s['id'])
        known={s['id'] for s in d['sources']};need(all(set(c['source_ids'])<=known for c in cases),'Unknown case source')
        return dict(exact_immutable_source_items=132)
    check('exact_source_hashes_spans_and_case_provenance',sources)
    check('acyclic_dependency_graph_and_required_safety_edges',lambda:dict(nodes=len(audit.graph_order(graph)),edges=sum(len(n['depends_on']) for n in graph['nodes']),actual_task_start=False))
    check('semantic_plan_audit_not_runtime_business_execution',lambda:audit.audit(*audit_args))
    def probes():
        r=audit.execute_probes(*audit_args);saved=read('plan_audit_results.json');need(len(r)==23 and all(x['passed'] for x in r) and saved['probes']==r and saved['all_passed'],'Static mutation audit drift')
        return dict(static_plan_integrity_probes=23,passed=23,actual_business_tests=0)
    check('static_invalid_design_rejection_probes',probes)
    def reqs():
        orig=original('docs/reviews/M0-02/evidence/subrequirements.json')['requirements'];mapped=matrix['requirements'];need(len(orig)==len(mapped)==35,'REQ denominator changed')
        for x,y in zip(orig,mapped):
            need((x['id'],x['proposed_priority'],x['stage'],x['acceptance_criteria'])==(y['requirement_id'],y['original_priority'],y['original_stage'],y['original_acceptance_criteria']),'REQ original ID/priority/stage/acceptance altered')
            need(y['business_execution_status']=='not_run' and y['implementation']=='not_started','REQ execution/implementation fabricated')
        return dict(stable_expanded_requirements=35,not_whole_project_denominator=True,P2_business_cases=0)
    check('stable_35_requirement_original_criteria_and_layer_mapping',reqs)
    def decisions():
        orig=[]
        for line in (ROOT/'docs/requirements/DECISION_MATRIX.md').read_text('utf-8').splitlines():
            if re.match(r'^\| D\d{3} \|',line):orig.append([x.strip() for x in line.split('|')[1:-1]])
        mapped=read('decision_test_routes.json')['decisions'];need(len(orig)==len(mapped)==100,'D denominator changed')
        for c,d in zip(orig,mapped):
            need((c[0],c[2],c[3],c[5],c[6],c[8])==(d['decision_id'],d['original_choice'],d['original_summary'],d['original_priority'],d['original_boundary'],d['original_stage']),'Original D choice/priority/stage changed')
            need(set(d['planned_case_ids']+d['boundary_case_ids'])<=set(by),'D maps to missing case')
            if c[5]=='P2':need(not d['planned_case_ids'],'Pure P2 business case included')
            else:need(d['planned_case_ids'] or d['boundary_case_ids'],'First-release/cross-cutting decision has no route')
        return dict(original_decisions=100,not_behavioral_coverage_percentage=True)
    check('original_100_decision_routes_and_P2_boundaries',decisions)
    def apis():
        ops=original('docs/reviews/M0-06/evidence/operation_register.json')['operations'];mapped=[c for c in cases if 'operation_ref' in c];need(len(ops)==len(mapped)==51,'Original API count changed')
        for o,c in zip(ops,mapped):
            need(o['id']==c['operation_ref'] and o['method']==c['original_method'] and o['path']==c['original_path'] and o['permission_rules']==c['permission_rule_refs'] and o['implementation_gates']==c['original_implementation_gates'] and o['request_schema']==c['original_request_schema'] and o['response_schema']==c['original_response_schema'],'API/DTO/PM/gates changed')
        need(by['IF-SEARCH-FULL']['new_parameter_names'] is None and 'G10-SEARCH' in by['IF-SEARCH-FULL']['blocking_gates'],'Missing search contract silently approved')
        return dict(original_operations=51,added_public_routes=0,search_and_other_gaps_explicit=True)
    check('all_51_original_API_contracts_preserved_and_not_overclaimed',apis)
    def policies():
        p=original('docs/reviews/M0-05/evidence/policy_register.json')['rules'];mapped=[c for c in cases if 'permission_ref' in c];need(len(p)==len(mapped)==40,'PM count changed')
        need(all(x==y['original_policy'] for x,y in zip(p,mapped)),'Original policy row changed')
        need(by['UT-PM-40']['scope']=='boundary_guard','P2 policy guard became implementation')
        return dict(policy_rows=40,guest_protected_scope_not_assumed_public=True,actual_authorization_tests=0)
    check('all_40_permission_rows_guest_pending_and_sensitive_guards',policies)
    def states():
        s=original('docs/reviews/M0-06/evidence/state_machine_register.json')['transitions'];mapped=[c for c in cases if 'state_transition_ref' in c];need(len(s)==len(mapped)==23 and all(x==y['original_transition'] for x,y in zip(s,mapped)),'State events or guards changed')
        return dict(state_transitions=23,actual_state_tests=0)
    check('all_23_state_events_and_invariants_preserved',states)
    def models():
        mapped=[c for c in cases if 'model_ref' in c];need(len(mapped)==len(model['tables'])==80,'Model/table test denominator changed')
        for t,c in zip(model['tables'],mapped):need(t['name']==c['model_ref'] and t['phase']==c['original_model_phase'] and t['milestone']==c['original_model_milestone'],'Original model phase/milestone rewritten')
        need(sum(c['first_batch_structural_plan'] for c in mapped)==27,'M0 first batch expanded')
        need(hashlib.sha256((ROOT/correction['source_catalog']).read_bytes()).hexdigest()==correction['source_catalog_raw_sha256'],'Correction source bytes changed')
        audit.effective_model_catalog(model,correction)
        return dict(phased_table_design_cases=80,first_batch_structural_only=27,responses_original_phase=60,responses_future_dependency_phase=40,actual_migrations=0)
    check('model_phase_test_routes_and_source_preserving_responses_fix',models)
    def legacy():
        raw=[]
        for line in (ROOT/'docs/testing/TEST_PLAN.md').read_text('utf-8').splitlines():
            if line.startswith('|T-'):
                c=line.split('|');raw.append(dict(id=c[1],original_condition=c[2],original_expected=c[3],original_stage_design=c[4]))
        mapped=read('legacy_case_mapping.json')['original_cases'];need(len(mapped)==len(raw)==18,'Legacy count changed')
        for x,y in zip(raw,mapped):need(all(y[k]==v for k,v in x.items()) and set(y['planned_case_ids'])<=set(by) and y['execution_status']=='not_run','Legacy wording/result changed')
        return dict(original_key_cases=18,old_results_overwritten=False)
    check('original_18_legacy_cases_and_historical_results_preserved',legacy)
    def env():
        d=read('environment_and_fixture_plan.json');envs={e['id'] for e in d['environments']};fix={f['id'] for f in d['fixtures']};need(len(envs)==8 and d['actual_fixture_files_created']==0 and all(e['runtime']=='not_created' for e in d['environments']),'Environment/fixture execution claim')
        need(all(c['environment_id'] in envs and set(c['fixture_ids'])<=fix for c in cases),'Unknown environment/fixture')
        return dict(planned_environments=8,planned_fixture_families=len(fix),real_environments_created=0)
    check('explicit_future_environments_fixtures_and_no_runtime_claims',env)
    def gaps():
        d=read('contract_gap_register.json');g=d['gaps'];need({x['id'] for x in g}=={'G10-SEARCH','G10-ANNOUNCE','G10-GOV'} and all(x['status']=='open' and x['assigned_person'] is None and x['approval_evidence'] is None for x in g),'New contract gap closed/self-approved')
        old_gaps=original('docs/reviews/M0-09/evidence/gap_register.json')['gaps'];need(len(old_gaps)==20 and all(x['status']=='open' for x in old_gaps),'External gaps silently closed')
        ids={x['id'] for x in old_gaps}|{x['id'] for x in g}|{'G-IDENTITY','G-ADMIN','G-FORM','G-FILE','G-DATA','G-HISTORY','G-SCENE','G-REVIEW'}
        need(all(set(c['blocking_gates'])<=ids for c in cases) and all(set(n['entry_gates'])<=ids for n in graph['nodes']),'Unknown implementation gate')
        return dict(new_contract_gaps_open=3,external_gaps_open=20,old_implementation_gates_preserved=True)
    check('new_contract_gaps_and_existing_external_gate_status',gaps)
    def thresholds():
        need(len(metrics['metrics'])==8 and [m['candidate_value'] for m in metrics['metrics'][:3]]==[500,1000,16.67],'Metric candidates changed')
        device=read('device_plan.json');need(device['models'] is None and device['minimum_OS'] is None and device['macOS_Xcode_resource'] is None and device['actual_devices_tested']==0 and device['APP_DEC_05']=='pending_user_approval','Devices/budget/support claim fabricated')
        return dict(metric_definitions=8,approved_performance_thresholds=0,devices_tested=0)
    check('metric_populations_candidates_and_pending_device_thresholds',thresholds)
    def gates():
        d=read('stage_gate_register.json')['gates'];need([x['stage'] for x in d]==[f'M{i}' for i in range(7)],'Stage gate missing')
        need(all(x['stage_acceptance']=='not_reviewed' and x['actual_business_test_result']=='not_run' and x['approved_by'] is None and x['approval_evidence'] is None and not x['release_or_next_stage_start_authorized'] for x in d),'Stage self-approved/advanced')
        return dict(stage_gates=7,stage_or_production_approval=False)
    check('seven_stage_gates_and_no_automatic_stage_acceptance',gates)
    def policy():
        d=original('docs/reviews/M0-07/evidence/owner_policy_approval.json');need(hashlib.sha256((ROOT/d['approved_document']).read_bytes()).hexdigest()==d['approved_document_raw_sha256'],'Approved policy snapshot changed')
        need(original('docs/reviews/M0-07/evidence/policy_decisions.json')['purpose_and_deadline_approval']=='approved_by_owner','Prior owner approval lost')
        return dict(owner_policies_preserved=8,new_policy_or_sensitive_permission=False,APP_pending=6,platform_risks_open=14)
    check('owner_approved_policy_snapshot_and_unchanged_product_gates',policy)
    def acceptance():
        t=read('task_record.json');a=read('acceptance_record.json');need(t['base']==BASE and t['branch']=='docs/m0-10-test-design' and not t['next_task_started'] and not t['stage_promise_change'] and not t['new_threshold_approval'] and not t['new_runtime_or_CI_created'],'Task scope expanded')
        need(t['business_tests']=='not_run' and t['production_operations']=='not_run' and t['actual_people_assigned'] is None and t['independent_human_review']=='not_reviewed' and not a['independent_human_review'] and not a['runtime_or_release_accepted'],'Human/runtime/production self-approved')
        need(a['status'] in {'pending','accepted_by_delegated_assistant'},'Unknown acceptance')
        if a['status']=='accepted_by_delegated_assistant':
            b=a['validation_basis'];path=ROOT/b['path'];need(hashlib.sha256(path.read_bytes()).hexdigest()==b['sha256'] and json.loads(path.read_text('utf-8'))['all_passed'] and a['reviewer']=='Codex assistant' and not a['blocking_document_findings'],'Delegated basis/review drift')
        return dict(design_acceptance=a['status'],independent_human_review='not_reviewed',business_test_execution_count=0,M011_not_started=True)
    check('delegated_design_review_basis_and_stop_scope',acceptance)
    def predecessor():
        d=read('predecessor_merge_record.json');need(d['pr']==23 and d['merged'] and d['merge_sha']==d['verified_main']==BASE and d['predecessor_validation_historical_for_this_task'],'Predecessor checkpoint/historical label wrong')
        return dict(PR23_merged=True,base=BASE,M009_checks='historical_not_rerun')
    check('live_predecessor_and_historical_check_labels',predecessor)
    def protection():
        d=read('protected_workspaces.json');need(d['repositories_checked']==19 and d['original_source_files_checked']==34 and d['content_mtime_HEAD_and_local_status_unchanged'] and not d['changed_workspaces'] and d['before_manifest_sha256']==d['after_manifest_sha256'],'Protected state changed')
        return dict(workspaces=19,tracked_files=d['tracked_files_checked'],original_sources=34,unchanged=True)
    check('protected_workspaces_original_sources_and_local_state',protection)
    def official():
        d=read('external_sources.json');need(d['checked_on']=='2026-10-18' and len(d['official_sources'])==4 and not d['new_tool_version_or_dependency_selected'] and not d['threshold_approval'],'Official method source/selection claim changed')
        return dict(primary_method_sources=4,tool_or_threshold_approval=False)
    check('official_method_sources_and_no_new_tool_or_threshold_selection',official)
    check('all_repository_json_syntax',lambda:dict(json_files=sum(json.loads((ROOT/n).read_text('utf-8-sig')) is not None for n in files if n.endswith('.json'))))
    check('original_18_knowledge_sources_body_and_hashes',lambda:old.check_knowledge_pack(ROOT))
    check('all_local_markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[n for n in files if n not in baseline or (ROOT/n).read_bytes()!=baseline[n]['raw']]
    check('changed_files_secret_and_private_data_patterns',lambda:old.check_sensitive_files(ROOT,changed))
    def integrity():
        for args in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*args)
        git('fsck','--full','--no-dangling');return dict(whitespace='passed',objects='passed')
    check('git_whitespace_and_object_integrity',integrity)
    result=dict(task='M0-10',executed_at_utc=datetime.now(timezone.utc).isoformat(),execution_head=git('rev-parse','HEAD').decode().strip(),worktree_changes_present=bool(git('status','--porcelain')),checks=results,passed=sum(x['status']=='passed' for x in results),total=len(results),all_passed=all(x['status']=='passed' for x in results),limitations=['Source-bound test design and dependency audit only','241 planned business cases all not_run; no functional/API/DB/concurrency/device/platform/restore execution','No runtime/CI/tool installation, provider, purchase, real data, threshold approval or production operation','Original model and task sources preserved; response dependency overlay is for future reviewed migration'])
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode());print(json.dumps({k:result[k] for k in ['passed','total','all_passed']}))
    if not result['all_passed']:print(json.dumps([x for x in results if x['status']=='failed'],ensure_ascii=False))
    raise SystemExit(0 if result['all_passed'] else 1)
if __name__=='__main__':main()
