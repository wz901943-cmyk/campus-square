"""M0-09 documentation and static configuration audit. No external service operations."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,importlib.util,json,subprocess,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4];DOC=ROOT/'docs/reviews/M0-09';EV=DOC/'evidence'
BASE='dea76eefcc8d3043d73d6941b9f4429286a9b7c3'
ACTIVE={'AGENTS.md','PROJECT_CONTEXT.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def read(name):return json.loads((EV/name).read_text('utf-8'))
def need(ok,text):
    if not ok:raise ValueError(text)
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);args=p.parse_args();dest=args.output.resolve()
    if dest.is_relative_to(ROOT):need(dest.parent==EV and dest.name in {'validation_preacceptance.json','validation_results.json'},'Unexpected repository write')
    old=module('original_checks',ROOT/'scripts/check_m0_01.py');probe=module('isolation_probe',EV/'isolation_probe.py')
    plan=read('environment_plan.json');contract=read('config_contract.json');services=read('service_register.json')['services'];gaps=read('gap_register.json')['gaps'];results=[]
    def check(name,fn):
        try:
            actual=fn()
            if isinstance(actual,dict) and actual.get('passed') is False:raise ValueError(json.dumps(actual,ensure_ascii=False))
            results.append(dict(name=name,status='passed',actual=actual))
        except Exception as exc:results.append(dict(name=name,status='failed',error=str(exc)))
    files=[n.decode() for n in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if n];base=old.git_tree(ROOT,BASE)
    def scope():
        changed=[]
        for n,item in base.items():
            need((ROOT/n).is_file(),'Missing baseline: '+n);raw=(ROOT/n).read_bytes()
            if raw!=item['raw']:
                changed.append(n);need(n in ACTIVE,'Frozen file changed: '+n)
                if n!='CHATGPT_KNOWLEDGE_PACK.md':need(raw.endswith(item['raw']),'Historical body rewritten: '+n)
        new=sorted(set(files)-set(base));need(all(n.startswith('docs/reviews/M0-09/') and Path(n).suffix in {'.md','.json','.py'} for n in new),'Unexpected runtime/config/CI/business scope')
        need(set(changed)==ACTIVE,'Missing active governance/snapshot update')
        return dict(baseline_files=len(base),unchanged_baseline=len(base)-len(changed),active_changes=changed,new_stage_files=len(new),runtime_cloud_CI_files_added=0)
    check('immutable_baseline_and_document_only_scope',scope)
    def sources():
        d=read('source_register.json');need(d['base']==BASE,'Wrong source base');need(len(d['sources'])==len({s['id'] for s in d['sources']})==46,'Source denominator changed')
        for s in d['sources']:
            path=(ROOT/s['path']).resolve();need(path.is_relative_to(ROOT),'External source file');raw=path.read_bytes();lines=raw.decode('utf-8-sig').splitlines()
            need(hashlib.sha256(raw).hexdigest()==s['raw_sha256'],'Source bytes changed: '+s['id']);need('\n'.join(lines[s['line_start']-1:s['line_end']])==s['excerpt'],'Source excerpt changed: '+s['id'])
        return dict(exact_sources=46)
    check('exact_immutable_source_spans_and_hashes',sources)
    check('three_disabled_environment_profiles_and_unique_reference_boundaries',lambda:probe.audit(plan,contract))
    def synthetic():
        r=probe.execute_probes(plan,contract);need(all(x['passed'] for x in r),'Static audit mutation failure')
        return dict(static_design_probes=len(r),passed=sum(x['passed'] for x in r),negative_variants=len(r)-1,real_network_IAM_tests=0)
    check('static_environment_misconfiguration_rejection_probes',synthetic)
    def inventory():
        need([s['id'] for s in services]==[f'SVC-{i:02}' for i in range(1,20)],'19 service IDs missing')
        classes={x['id'] for x in json.loads((ROOT/'docs/reviews/M0-07/evidence/data_classification.json').read_text('utf-8'))['classes']}
        for s in services:
            need(s['assigned_person'] is None and s['real_service_test']=='not_run' and s['simulation']=='none_run_this_task','Invented person/service test')
            need(set(s['data_classes'])<=classes and s['required_before'] and s['gap_ids'],'Service data/gate missing')
            if s['id']!='SVC-01':
                need(all(s[k] is None for k in ['provider','account_id','region','actual_resource_id','ownership_evidence']),'Unknown target invented')
                need(not s['live_api_accessed'] and s['actual_status']=='unconfigured_not_accessed','Unknown account accessed/ready')
        return dict(services=19,repository_metadata_observed=1,unconfigured_services=18,real_service_tests=0)
    check('service_ownership_real_status_and_unknown_account_separation',inventory)
    def roles():
        r=read('access_roles.json');need(len(r['roles'])==12 and len({x['id'] for x in r['roles']})==12,'12 distinct roles missing')
        need(all(x['assigned_person'] is None and not x['actual_grants_created'] and x['denied_scope'] for x in r['roles']),'Self-granted/unnamed roles')
        need(not r['secret_values_recorded'] and 'MFA' in r['sensitive_access_requires'] and 'named_authorized_task' in r['sensitive_access_requires'],'Sensitive conditions dropped')
        return dict(proposed_roles=12,actual_grants=0,actual_people_assigned=0)
    check('least_privilege_roles_sensitive_conditions_and_null_personnel',roles)
    def flows():
        d=read('network_flows.json');need(d['default']=='deny' and d['cross_environment']=='deny' and len(d['routes'])==9,'Flow default widened')
        need(all(not f['cross_environment_allowed'] and f['status']=='design_only_not_executed' and f['gate'] for f in d['routes']),'Executed/unguarded route claim')
        need(d['real_connectivity_test']=='not_run' and d['third_party_egress']=='deny_until_specific_provider_data_scope_and_authorization','Third-party/runtime boundary widened')
        return dict(designed_flows=9,cross_environment_allowed=False,real_connectivity_test='not_run')
    check('same_environment_network_and_third_party_data_boundaries',flows)
    def gates():
        ids={g['id'] for g in gaps};need(ids=={f'G09-{i:02}' for i in range(1,21)},'20 gaps missing')
        source_ids={s['id'] for s in read('source_register.json')['sources']}
        for g in gaps:
            need(g['status']=='open' and g['assigned_person'] is None and g['approval_record'] is None and g['closure_evidence'] is None,'Gap/person/approval invented')
            need(g['blocks'] and g['suggested_role'] and g['next_verification'] and set(g['source_ids'])<=source_ids,'Gap missing next action/milestone/source')
        need(all(set(s['gap_ids'])<=ids for s in services),'Service has unknown gap')
        need({g for s in services for g in s['gap_ids']}|{g for r in read('requirement_coverage.json')['requirements'] for g in r['gap_ids']}|{'G09-20'}==ids,'A gap has no service/requirement/sensitive personnel relationship')
        d=read('gap_register.json');need(d['APP_pending']==6 and d['platform_risks_open']==14 and not d['M007_policy_change'],'Old risks or policy changed')
        return dict(open_gaps=20,APP_pending=6,platform_risks_open=14)
    check('every_gap_has_milestone_role_next_verification_and_open_status',gates)
    def cost():
        d=read('resource_cost_model.json');need(d['status']=='unpriced_not_a_quote' and len(d['components'])==10,'Cost model denominator changed')
        need(all(d[k] is None for k in ['currency','region','monthly_cap','warning_threshold']),'Budget/region invented')
        need(not d['purchase_authorized'] and not d['production_auto_shutdown'],'Cost authority widened')
        need(all(all(x[k] is None for k in ['quantity','unit_price','subtotal','quote_url','quote_observed_at','assigned_person']) and x['unit'] and x['formula'] for x in d['components']),'Quote/person/zero-cost invented')
        return dict(unpriced_components=10,quote_or_spend_claim=False,purchase_approved=False)
    check('unknown_cost_inputs_are_not_zero_and_no_purchase_authority',cost)
    def policy():
        d=json.loads((ROOT/'docs/reviews/M0-07/evidence/policy_decisions.json').read_text('utf-8'));approval=json.loads((ROOT/'docs/reviews/M0-07/evidence/owner_policy_approval.json').read_text('utf-8'))
        need(d['purpose_and_deadline_approval']=='approved_by_owner' and len(d['proposals'])==8,'Prior owner policy lost')
        need(hashlib.sha256((ROOT/approval['approved_document']).read_bytes()).hexdigest()==approval['approved_document_raw_sha256'],'Approved snapshot changed')
        need(not read('task_record.json')['policy_change'] and not read('gap_register.json')['M007_policy_change'],'New policy self-approved')
        return dict(owner_policies_preserved=8,real_collection_approved=False,new_policy_approval=False)
    check('approved_predecessor_data_policy_and_platform_gates_preserved',policy)
    def github():
        d=read('github_authorization.json');t=d['target_repository'];need(t['full_name']=='wz901943-cmyk/campus-square' and t['private'] and t['default_branch']=='main','Wrong repository/visibility')
        need(t['permissions']['push'] and d['observed_main']==BASE and d['observed_main_protected'] is False,'Actual observation mismatch')
        need(d['future_CI']['status']=='not_created' and d['future_CI']['production_deployment_workflow']=='not_created','Future CI executed')
        denied=d['not_authorized_by_admin_capability']
        need(all(any(category in item for item in denied) for category in ['visibility','Secrets','IAM','CI workflows','other repositories','purchase']),'An administrative capability was confused with task authority')
        need('Historical' in d['authorization_basis']['M008_exact_38_file_authorization'],'Old exact-file consent overextended')
        return dict(target=t['full_name'],private=True,metadata_only=True,CI_configured=False,production_authorized=False)
    check('exact_repository_authorization_capability_and_future_CI_separation',github)
    def reqs():
        a=json.loads((ROOT/'docs/reviews/M0-02/evidence/subrequirements.json').read_text('utf-8'))['requirements'];b=read('requirement_coverage.json')['requirements'];need(len(a)==len(b)==35,'REQ denominator changed')
        service_ids={s['id'] for s in services};gap_ids={g['id'] for g in gaps}
        for x,y in zip(a,b):
            need((x['id'],x['proposed_priority'],x['stage'])==(y['requirement_id'],y['original_priority'],y['original_stage']),'REQ priority/stage changed')
            need(set(y['service_ids'])<=service_ids and set(y['gap_ids'])<=gap_ids and y['implementation']=='not_started' and y['service_test']=='not_run','REQ mapping/claim invalid')
            if x['proposed_priority']=='P2':need(not y['service_ids'] and not y['gap_ids'],'P2 service included')
        return dict(stable_requirements=35,P2_implementation=False)
    check('stable_requirement_priorities_stages_and_P2_exclusion',reqs)
    def cases():
        d=read('walkthroughs.json')['cases'];need([x['id'] for x in d]==[f'EC-{i:02}' for i in range(1,35)],'Written case IDs missing')
        need(all(x['precondition'] and x['expected'] and x['method']=='written_design_walkthrough_not_runtime_test' for x in d),'Unclear/mislabeled scenario')
        return dict(written_cases=34,runtime_tests=0)
    check('written_environment_privacy_cost_and_production_request_scenarios',cases)
    def readiness():
        d=read('runtime_readiness.json');need(d['dev_runtime']==d['test_runtime']=='not_provisioned' and d['production']=='not_authorized_not_accessed','Runtime claim invented')
        need(not d['real_services_ready'] and not d['real_student_data_collected'] and d['simulation_services_run']==d['cloud_resources_created']==0 and not d['next_task_started'],'Readiness/scope expanded')
        need(d['real_people_assigned'] is None and d['runtime_network_IAM_TLS_backup_test']=='not_run','Runtime/person claim invented')
        return dict(real_services_ready=False,runtime_tests='not_run',cloud_created=0,simulations_run=0)
    check('runtime_readiness_and_design_acceptance_are_distinct',readiness)
    def acceptance():
        t=read('task_record.json');a=read('acceptance_record.json');need(t['base']==BASE and t['branch']=='docs/m0-09-environments' and not t['next_task_started'],'Task drift')
        need(t['actual_people_assigned'] is None and t['independent_human_review']=='not_reviewed' and not a['independent_human_review'] and not a['runtime_or_release_accepted'],'Independent human/production self-approved')
        need(t['cloud_access']=='not_run' and t['production_operations']=='not_run' and not t['budget_approval'] and not t['provider_selection'] and not t['new_CI_or_IAM_configuration'],'External action expanded')
        need(a['status'] in {'pending','accepted_by_delegated_assistant'},'Unknown acceptance status')
        if a['status']=='accepted_by_delegated_assistant':
            need(a['reviewer']=='Codex assistant' and not a['blocking_document_findings'],'Acceptance missing review/has blockers')
            b=a['validation_basis'];path=ROOT/b['path'];need(hashlib.sha256(path.read_bytes()).hexdigest()==b['sha256'] and json.loads(path.read_text('utf-8'))['all_passed'],'Acceptance basis changed')
            need(read('runtime_readiness.json')['design_review']=='accepted_by_delegated_assistant','Acceptance readiness status differs')
        return dict(delegated_design_acceptance=a['status'],independent_human_review='not_reviewed',M010_not_started=True,production_not_approved=True)
    check('delegated_review_basis_scope_and_stop_conditions',acceptance)
    def predecessor():
        d=read('predecessor_merge_record.json');need(d['pr']==22 and d['merged'] and d['state']=='closed' and d['merge_sha']==d['verified_main']==BASE,'Predecessor live checkpoint wrong')
        need(d['after_merge_checks']['historical_for_this_task'] and d['after_merge_checks']['not_rerun_on_M009'],'Historical checks mislabeled')
        return dict(PR22_merged=True,base=BASE,M008_evidence='historical_not_current_rerun')
    check('live_predecessor_merge_and_historical_evidence_labels',predecessor)
    def protection():
        d=read('protected_workspaces.json');need(d['repositories_checked']==18 and d['original_source_files_checked']==34 and d['content_mtime_HEAD_and_local_status_unchanged'] and not d['changed_workspaces'],'Protected workspace changed')
        need(d['before_manifest_sha256']==d['after_manifest_sha256'] and d['full_manifests_local_only'],'Protected manifest mismatch')
        return dict(workspaces=18,tracked_files=d['tracked_files_checked'],original_sources=34,unchanged=True)
    check('protected_other_workspaces_sources_and_local_state',protection)
    def official():
        d=read('external_sources.json');s=d['official_sources'];need(d['checked_on']=='2026-10-18' and len(s)==6,'Official source count/date changed')
        need(sum(x['status']=='checked' for x in s)==5 and sum(x['status']=='inaccessible' for x in s)==1,'Unreadable source silently filled')
        need(next(x for x in s if x['id']=='WX-MOBILE')['status']=='inaccessible' and not d['new_provider_or_version_selected'] and not d['legal_or_platform_approval'],'Source/policy scope changed')
        return dict(official_pages_checked=5,inaccessible=1,unread_content_not_inferred=True,new_provider_version_selected=False)
    check('primary_technical_sources_and_inaccessible_page_gaps',official)
    check('all_repository_json_syntax',lambda:dict(json_files=sum(json.loads((ROOT/n).read_text('utf-8-sig')) is not None for n in files if n.endswith('.json'))))
    check('original_18_knowledge_sources_body_and_hashes',lambda:old.check_knowledge_pack(ROOT))
    check('all_local_markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[n for n in files if n not in base or (ROOT/n).read_bytes()!=base[n]['raw']]
    check('changed_files_secret_and_private_data_patterns',lambda:old.check_sensitive_files(ROOT,changed))
    def integrity():
        for a in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*a)
        git('fsck','--full','--no-dangling');return dict(whitespace='passed',objects='passed')
    check('git_whitespace_and_object_integrity',integrity)
    d=dict(task='M0-09',executed_at_utc=datetime.now(timezone.utc).isoformat(),execution_head=git('rev-parse','HEAD').decode().strip(),worktree_changes_present=bool(git('status','--porcelain')),checks=results,passed=sum(x['status']=='passed' for x in results),total=len(results),all_passed=all(x['status']=='passed' for x in results),limitations=['Non-runnable design and static configuration audit only','No VM/container/cloud/CI creation or external credentials/account access','No runtime network, IAM, TLS, database, queue, malware scan, platform login, device or restore tests','No real student data, purchase, sensitive permission, professional applicability or production approval'])
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode());print(json.dumps({k:d[k] for k in ['passed','total','all_passed']}))
    if not d['all_passed']:print(json.dumps([x for x in results if x['status']=='failed'],ensure_ascii=False))
    raise SystemExit(0 if d['all_passed'] else 1)
if __name__=='__main__':main()
