"""Read-only project checks plus explicit synthetic design-model probes.

Run with --output to a new evidence file or an external task-tools path.
Passing does not approve policy, implement services, or demonstrate compliance.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,importlib.util,json,subprocess,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
OUT=ROOT/'docs/reviews/M0-07';EV=OUT/'evidence'
BASE='08d421890bd9161faa66856f0263b9a38ff685f2'
ACTIVE={'AGENTS.md','PROJECT_CONTEXT.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def read(name):return json.loads((EV/name).read_text('utf-8'))
def need(ok,message):
    if not ok:raise ValueError(message)
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args()
    destination=a.output.resolve()
    if destination.is_relative_to(ROOT):need(destination.parent==EV and destination.name in {'validation_preconfirmation.json','validation_results.json','validation_preacceptance.json','validation_after_acceptance.json'},'Unexpected repository output')
    old=load_module('original_checks',ROOT/'scripts/check_m0_01.py')
    results=[]
    def check(name,fn):
        try:
            result=fn()
            if isinstance(result,dict) and result.get('passed') is False:raise ValueError(json.dumps(result,ensure_ascii=False))
            results.append({'name':name,'status':'passed','actual':result})
        except Exception as exc:results.append({'name':name,'status':'failed','error':str(exc)})
    files=[n.decode() for n in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if n]
    base=old.git_tree(ROOT,BASE)
    def scope():
        changed=[]
        for name,item in base.items():
            need((ROOT/name).is_file(),'Baseline file removed: '+name)
            raw=(ROOT/name).read_bytes()
            if raw!=item['raw']:
                changed.append(name);need(name in ACTIVE,'Immutable baseline changed: '+name)
                if name!='CHATGPT_KNOWLEDGE_PACK.md':need(raw.endswith(item['raw']),'Historical governance body rewritten: '+name)
        new=sorted(set(files)-set(base))
        need(all(n.startswith('docs/reviews/M0-07/') and Path(n).suffix in {'.md','.json','.py'} for n in new),'Out-of-scope new file')
        return {'baseline_files':len(base),'changed_active':changed,'unchanged_baseline':len(base)-len(changed),'new_files':len(new),'historical_governance_bodies_preserved':5}
    check('frozen_baseline_and_narrow_scope',scope)
    def sources():
        s=read('source_register.json')['sources'];need(len(s)==49 and len({x['id'] for x in s})==49,'Source denominator changed')
        for x in s:
            path=(ROOT/x['path']).resolve();need(path.is_relative_to(ROOT),'Source outside repository')
            raw=path.read_bytes();lines=raw.decode('utf-8-sig').splitlines()
            need(hashlib.sha256(raw).hexdigest()==x['raw_sha256'],'Source bytes changed: '+x['id'])
            need('\n'.join(lines[x['line_start']-1:x['line_end']])==x['excerpt'],'Source span changed: '+x['id'])
        return {'exact_source_items':len(s),'external_legal_content_not_invented':True}
    check('source_raw_hashes_and_exact_spans',sources)
    classes=read('data_classification.json')['classes'];rules=read('retention_register.json')['rules']
    def classification():
        need([c['id'] for c in classes]==[f'DC-{i:02}' for i in range(1,26)],'25 classes required')
        ids={r['id'] for r in rules};sources={s['id'] for s in read('source_register.json')['sources']}
        for c in classes:
            need(all(c.get(k) for k in ['minimal_fields','purpose','access','withdrawal_and_deletion','backup','restore']),'Missing lifecycle field')
            need(c['retention_id'] in ids and set(c['source_ids'])<=sources,'Broken policy/source relation')
            need(c['legal_basis'] is None and c['approval_status']=='approved_by_owner','Legal basis invented or owner policy status inconsistent')
            need(len(c['forbidden_uses'])==4,'Purpose restriction lost')
        return {'data_classes':25,'risk_labels':'project classification only','real_collection':'blocked'}
    check('data_minimization_purpose_access_and_lifecycle',classification)
    def retention():
        d=read('retention_register.json');need(len(rules)==12 and not d['effective_for_real_data'],'Policy count or status differs')
        by={r['id']:r for r in rules}
        need(by['RT-06']['unit']=='calendar_months' and by['RT-06']['proposed_value']==6,'Calendar-month statutory category lost')
        need(by['RT-12']['unit']=='years_minimum_if_applicable','PIA record retention confused with consent records')
        need(by['RT-11']['unit']=='days_after_last_copy','Deletion ledger expires before backups')
        for r in rules:need(r['approved_by']=='project_owner_current_chat' and r['approved_at'] is None and r['approval_evidence']=='docs/reviews/M0-07/evidence/owner_policy_approval.json','Policy approval missing or timestamp fabricated')
        return {'retention_rules':12,'finite_backup_and_ledger_dependency':True,'owner_confirmation':'explicitly_recorded','professional_applicability':'pending'}
    check('retention_triggers_units_and_approval_boundaries',retention)
    def reqs():
        original=json.loads((ROOT/'docs/reviews/M0-02/evidence/subrequirements.json').read_text('utf-8'))['requirements']
        mapped=read('requirement_coverage.json')['requirements']
        need(len(mapped)==len(original)==35,'Requirement denominator changed')
        for x,y in zip(mapped,original):
            need(x['requirement_id']==y['id'] and x['stage_priority']==y['proposed_priority'] and x['original_stage']==y['stage'],'REQ stage/priority changed')
            need(set(x['data_classes'])<={c['id'] for c in classes},'Unknown class in REQ mapping')
            need(x['feature_implementation']=='not_started','Design mapping called implementation')
        return {'requirements':35,'priority_and_stage':'preserved','feature_completion_claim':False}
    check('original_35_requirements_and_priority_preservation',reqs)
    def file_rules():
        d=read('file_rule_register.json');need([x['id'] for x in d['rules']]==[f'FL-{i:02}' for i in range(1,13)],'File rules missing')
        need(d['transfer_service']=='not_implemented' and not d['storage_or_scanner_selected'],'Real service claim invented')
        text=(OUT/'FILE_SECURITY_CONTRACT.md').read_text('utf-8')
        need(all(t in text for t in ['self_verification','预签名GET','按块','EXIF/GPS','deletion_pending','M1先建立']),'Critical file boundary absent')
        return {'file_design_rules':12,'M1_private_file_predecessor':'explicit','live_transfer_scanner':'not_run'}
    check('file_isolation_revalidation_and_failure_contract',file_rules)
    def walkthroughs():
        s=read('walkthroughs.json')['scenarios'];need(len(s)==40,'Walkthrough count differs')
        covered=set()
        for x in s[:25]:
            need(all(x.get(k) for k in ['collection','upload_or_storage','use','withdrawal_or_deletion','backup','restore','expected']),'Incomplete per-class lifecycle')
            covered.update(x['data_classes'])
        need(covered=={x['id'] for x in classes},'Lifecycle class coverage incomplete')
        need(all(x['method']=='written_walkthrough_not_runtime' for x in s),'Written case mislabeled runtime')
        return {'written_scenarios':40,'full_lifecycle_classes':25,'runtime_tests':0}
    check('per_class_lifecycle_and_failure_walkthroughs',walkthroughs)
    def synthetic():
        probe=load_module('design_probe',EV/'contract_probe.py');r=probe.execute()
        need(len(r)==58 and all(x['passed'] for x in r),'Synthetic counterexample failure')
        return {'synthetic_probes':len(r),'passed':len(r),'model_only':True,'real_api_storage_database_tests':0}
    check('synthetic_file_log_ledger_backup_counterexamples',synthetic)
    def policy_gate():
        d=read('policy_decisions.json');task=read('task_record.json');accept=read('acceptance_record.json')
        need(len(d['proposals'])==8 and all(x['status']=='approved_by_owner' for x in d['proposals']),'Owner confirmation status missing')
        approval=read('owner_policy_approval.json');path=ROOT/approval['approved_document']
        need(approval['answer']=='确认 POL-01～08，按方案继续验收与合并' and approval['approved_policy_ids']==[f'POL-{i:02}' for i in range(1,9)],'Explicit owner answer or approved range differs')
        need(hashlib.sha256(path.read_bytes()).hexdigest()==approval['approved_document_raw_sha256'],'Approved proposal snapshot changed')
        need(d['approver']=='project_owner_current_chat' and d['approved_at'] is None and d['approval_evidence']=='docs/reviews/M0-07/evidence/owner_policy_approval.json','Approval provenance/timestamp drift')
        need(not approval['real_data_collection_authorized'] and not approval['production_deletion_authorized'] and not approval['deployment_authorized'],'Policy approval expanded to production')
        need(d['real_data_collection']=='blocked' and d['task_acceptance'] in {'pending_delegated_final_review','accepted_by_delegated_assistant'},'Mandatory remaining gate lost')
        need(task['independent_human_review']=='not_reviewed' and not task['next_task_started'],'Human/next task scope expanded')
        need(accept['stage_acceptance'] in {'pending_delegated_final_review','accepted_by_delegated_assistant'} and accept['new_policy_approved'] is True and accept['owner_approval']==d['approval_evidence'],'Stage/policy distinction lost')
        if accept['validation_basis'] is not None:
            basis=accept['validation_basis'];path=ROOT/basis['path']
            need(hashlib.sha256(path.read_bytes()).hexdigest()==basis['sha256'],'Document review validation basis changed')
            need(json.loads(path.read_text('utf-8'))['all_passed'],'Document review basis did not pass')
        if accept['stage_acceptance']=='accepted_by_delegated_assistant':
            need(accept['validation_basis'] is not None and accept['reviewer']=='Codex assistant' and accept['document_review']=='accepted_by_delegated_assistant','Delegated acceptance missing passed evidence')
        return {'owner_purpose_deadline_confirmation':'approved_by_owner','delegated_document_review':accept['document_review'],'stage_acceptance':accept['stage_acceptance'],'real_collection':'blocked'}
    check('owner_policy_gate_and_truthful_acceptance',policy_gate)
    def constraints():
        text='\n'.join((OUT/n).read_text('utf-8') for n in ['RIGHTS_AND_DELETION_CONTRACT.md','STAGE_EXIT_REPORT.md','CLIENT_AND_THIRD_PARTY_BOUNDARY.md'])
        need(all(t in text for t in ['B06','G-HISTORY','G-REVIEW','APP-DEC-01','M0-08','P2']),'Prior gate not carried forward')
        need('仍未解除' in text and '不默认勾选' in text,'Deletion choice/stop condition lost')
        return {'APP_pending':6,'platform_risks_open':14,'D044_two_choices':'preserved_with_unresolved_platform_gate'}
    check('prior_product_anonymity_platform_and_stage_gates',constraints)
    def external():
        e=read('external_sources.json');need(len(e['sources'])==4 and not e['claim_of_project_compliance'],'External source/compliance claim drift')
        need(all(x['checked_on']=='2026-10-18' and x['url'].startswith('https://') for x in e['sources']),'External provenance missing')
        need(e['sources'][3]['sections']==['23'],'Current Cybersecurity Law article number incorrect')
        return {'official_sources_checked':4,'professional_project_review':'not_performed','unread_source_not_quoted':True}
    check('official_source_provenance_and_applicability_limits',external)
    def predecessor():
        d=read('predecessor_merge_record.json');need(d['merged'] and d['merge_sha']==BASE,'Unmerged/incorrect dependency')
        need(d['after_merge_checks']['historical_for_this_task'],'Historical validation called fresh')
        return {'PR20':'merged_at_live_verified_base','M006_checks':'historical 17/17; not current rerun'}
    check('verified_predecessor_and_historical_evidence_labels',predecessor)
    def protection():
        x=read('protected_workspaces.json');need(x['repositories_checked']==16 and x['original_source_files_checked']==34,'Protected denominator changed')
        need(x['content_mtime_HEAD_and_local_status_unchanged'] and not x['changed_workspaces'],'Protected workspaces changed')
        need(x['before_manifest_sha256']==x['after_manifest_sha256'],'Snapshot differs')
        return {'workspaces':16,'tracked_files':x['tracked_files_checked'],'source_files':34,'state':'unchanged'}
    check('protected_workspaces_and_original_source_files',protection)
    check('all_repository_json_syntax',lambda:{'json_files':sum(json.loads((ROOT/n).read_text('utf-8-sig')) is not None for n in files if n.endswith('.json'))})
    check('original_18_source_knowledge_pack_body_hashes',lambda:old.check_knowledge_pack(ROOT))
    check('local_markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[n for n in files if n not in base or (ROOT/n).read_bytes()!=base[n]['raw']]
    check('changed_files_secret_and_private_data_patterns',lambda:old.check_sensitive_files(ROOT,changed))
    def integrity():
        for args in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*args)
        git('fsck','--full','--no-dangling')
        return {'whitespace':'passed','git_objects':'passed'}
    check('git_whitespace_and_object_integrity',integrity)
    result={'task':'M0-07','executed_at_utc':datetime.now(timezone.utc).isoformat(),'execution_head':git('rev-parse','HEAD').decode().strip(),'worktree_changes_present':bool(git('status','--porcelain')),'checks':results,'passed':sum(x['status']=='passed' for x in results),'total':len(results),'all_passed':all(x['status']=='passed' for x in results),'stage_acceptance':read('acceptance_record.json')['stage_acceptance'],'limitations':['Document structure, exact source preservation and synthetic design model only','No real authentication, API, object storage, malware/EXIF pipeline, database restore, OS/device or vendor testing','Owner purposes/deadlines explicitly confirmed; professional applicability and legal/platform compliance not accepted']}
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['passed','total','all_passed','stage_acceptance']}))
    if not result['all_passed']:print(json.dumps([x for x in results if x['status']=='failed'],ensure_ascii=False))
    raise SystemExit(0 if result['all_passed'] else 1)
if __name__=='__main__':main()
