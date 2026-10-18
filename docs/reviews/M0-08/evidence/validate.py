"""M0-08 source-bound design checks. No database, DDL, migrations or services."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,importlib.util,json,subprocess,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4];OUT=ROOT/'docs/reviews/M0-08';EV=OUT/'evidence'
BASE='f3d228e14f151037c3d24a2d4c1d185103fbbbb0'
ACTIVE={'AGENTS.md','PROJECT_CONTEXT.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def read(n):return json.loads((EV/n).read_text('utf-8'))
def need(ok,text):
    if not ok:raise ValueError(text)
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args();dest=a.output.resolve()
    if dest.is_relative_to(ROOT):need(dest.parent==EV and dest.name in {'validation_preacceptance.json','validation_results.json'},'Refuse unexpected repository write')
    old=module('original_checks',ROOT/'scripts/check_m0_01.py');probe=module('model_probe',EV/'model_probe.py')
    model=read('model_catalog.json');by={t['name']:t for t in model['tables']};results=[]
    def check(name,fn):
        try:
            actual=fn()
            if isinstance(actual,dict) and actual.get('passed') is False:raise ValueError(json.dumps(actual,ensure_ascii=False))
            results.append({'name':name,'status':'passed','actual':actual})
        except Exception as exc:results.append({'name':name,'status':'failed','error':str(exc)})
    files=[n.decode() for n in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if n];base=old.git_tree(ROOT,BASE)
    def scope():
        changed=[]
        for n,item in base.items():
            need((ROOT/n).is_file(),'Baseline file missing: '+n);raw=(ROOT/n).read_bytes()
            if raw!=item['raw']:
                changed.append(n);need(n in ACTIVE,'Frozen baseline changed: '+n)
                if n!='CHATGPT_KNOWLEDGE_PACK.md':need(raw.endswith(item['raw']),'Historical body rewritten: '+n)
        new=sorted(set(files)-set(base));need(all(n.startswith('docs/reviews/M0-08/') and Path(n).suffix in {'.md','.json','.py'} for n in new),'Outside design scope/DDL/app file added')
        return {'baseline_files':len(base),'unchanged_baseline':len(base)-len(changed),'active_changes':changed,'new_stage_files':len(new),'historical_governance_bodies_preserved':5,'DDL_and_business_files_added':0}
    check('immutable_baseline_old_bodies_and_narrow_design_scope',scope)
    def sources():
        d=read('source_register.json');need(d['base']==BASE,'Source base drift')
        sources=d['sources'];need(len(sources)==len({s['id'] for s in sources})==71,'Source denominator changed')
        for s in sources:
            path=(ROOT/s['path']).resolve();need(path.is_relative_to(ROOT),'External source path')
            raw=path.read_bytes();lines=raw.decode('utf-8-sig').splitlines()
            need(hashlib.sha256(raw).hexdigest()==s['raw_sha256'],'Source bytes drift: '+s['id'])
            need('\n'.join(lines[s['line_start']-1:s['line_end']])==s['excerpt'],'Source excerpt drift: '+s['id'])
        return {'exact_source_items':71,'unchanged_predecessor_bytes':True}
    check('source_raw_hashes_and_exact_spans',sources)
    check('entity_column_key_constraint_and_phase_catalog',lambda:probe.validate_catalog(model))
    def plan():
        actual=probe.migration_plan(model);saved=read('migration_plan.json');need(actual==saved,'Saved migration plan differs')
        first=[t for b in actual['batches'] if b['phase']<=30 for t in b['create_order']]
        need(len(first)==27 and first.index('files')<first.index('verification_evidence'),'First batch has missing/forward file dependency')
        need(not actual['ddl_or_alembic_executed'] and actual['database_target'] is None,'DDL execution/DB target invented')
        return {'first_batch_entities':27,'phased_batches':8,'static_dependency_order':'passed','real_empty_database_upgrade':'not_run'}
    check('first_batch_closure_and_phased_forward_dependency_plan',plan)
    def form_map():
        defs=json.loads((ROOT/'docs/reviews/M0-06/contract_schemas.json').read_text('utf-8'))['$defs'];mapped=read('form_field_mapping.json')['categories'];need(len(mapped)==7,'Seven category maps missing')
        for c in mapped:
            props=defs[c['schema']]['properties'];need({f['api_field'].split('.',1)[1] for f in c['fields']}==set(props),'API details field lost/added: '+c['category'])
            for f in c['fields']:need(f['table'] in by and f['column'] in {x['name'] for x in by[f['table']]['columns']},'Field maps to nonexistent column')
        ui=read('ui_form_mapping.json')['forms'];need([x['id'] for x in ui]==[f'UIB-F{i:02}' for i in range(1,12)],'11 UI variants missing')
        need(all(x['table'] in by for x in ui),'UI form table missing')
        need(next(c for c in mapped if c['category']=='campus_life')['empty_details'],'Campus life got unapproved details')
        return {'categories':7,'ui_form_variants':11,'source':'exact M0-06 closed properties; pending requiredness stays gated'}
    check('seven_categories_eleven_forms_and_closed_field_mapping',form_map)
    def api_map():
        original=json.loads((ROOT/'docs/reviews/M0-06/evidence/operation_register.json').read_text('utf-8'))['operations'];mapped=read('api_model_mapping.json')['operations']
        need(len(mapped)==len(original)==51,'API denominator changed')
        for x,y in zip(mapped,original):
            need(all(x[k]==y[k] for k in ['id','method','path','request_schema','response_schema','permission_rules','implementation_gates']),'API/PM/gate changed: '+x['id'])
            need(set(x['tables'])<=set(by) and x['tables'],'Missing API model dependency')
            need(x['implementation']=='not_started','Model mapping called implemented')
        return {'operations':51,'original_DTO_PM_and_gates_preserved':True}
    check('all_51_existing_operation_model_dependencies',api_map)
    def reqs():
        original=json.loads((ROOT/'docs/reviews/M0-02/evidence/subrequirements.json').read_text('utf-8'))['requirements'];mapped=read('requirement_coverage.json')['requirements'];need(len(original)==len(mapped)==35,'REQ denominator drift')
        for x,y in zip(mapped,original):
            need(x['requirement_id']==y['id'] and x['original_priority']==y['proposed_priority'] and x['original_stage']==y['stage'],'REQ priority/stage drift')
            need(set(x['tables'])<=set(by),'REQ maps to absent table')
            if y['proposed_priority']=='P2':need(not x['tables'],'P2 mapped to first-release entity')
            else:need(x['tables'],'P1 missing model/projection dependency')
        return {'stable_requirements':35,'P2_entities_added':0,'business_completion_claim':False}
    check('stable_requirements_priorities_stages_and_P2_exclusion',reqs)
    def guards():
        g=read('transaction_guards.json')['guards'];expected={v for t in by.values() for v in t['transaction_guards']};need({x['id'] for x in g}==expected and len(g)==29,'Transaction guard missing')
        for x in g:need(set(x['tables'])=={t['name'] for t in by.values() if x['id'] in t['transaction_guards']} and x['runtime_validation']=='not_run','Guard relation/runtime claim drift')
        return {'transaction_and_authorization_contracts':29,'cross_table_CHECK_claim':False,'actual_guard_or_trigger_execution':'not_run'}
    check('row_integrity_vs_transaction_and_authorization_boundaries',guards)
    def synthetic():
        r=probe.execute_probes(model);need(len(r)==64 and all(x['passed'] for x in r),'Synthetic relation/catalog failure')
        return {'synthetic_design_probes':64,'passed':64,'actual_PostgreSQL_or_concurrency_tests':0}
    check('synthetic_catalog_relations_and_atomic_capacity_examples',synthetic)
    def cases():
        c=read('walkthroughs.json')['cases'];need([x['id'] for x in c]==[f'MC-{i:02}' for i in range(1,46)],'45 written model scenarios missing')
        need(all(x['precondition'] and x['expected'] and set(x['tables'])<=set(by) and x['method']=='written_design_walkthrough_not_database_test' for x in c),'Scenario without source models or mislabeled test')
        return {'written_cases':45,'database_tests':0}
    check('written_ownership_state_privacy_and_recovery_walkthroughs',cases)
    def data_policies():
        c=json.loads((ROOT/'docs/reviews/M0-07/evidence/data_classification.json').read_text('utf-8'))['classes'];classes={x['id']:x for x in c};p=json.loads((ROOT/'docs/reviews/M0-07/evidence/policy_decisions.json').read_text('utf-8'))
        need(p['purpose_and_deadline_approval']=='approved_by_owner' and not read('task_record.json')['policy_change'],'New data policy self-approved')
        for t in by.values():
            need(set(t['data_classes'])<=set(classes),'Unknown data class')
            need(set(t['retention_ids'])=={classes[k]['retention_id'] for k in t['data_classes']},'Retention rule changed')
        approval=json.loads((ROOT/'docs/reviews/M0-07/evidence/owner_policy_approval.json').read_text('utf-8'));path=ROOT/approval['approved_document'];need(hashlib.sha256(path.read_bytes()).hexdigest()==approval['approved_document_raw_sha256'],'Approved predecessor proposal altered')
        need('RT-07' not in by['outbox_events']['retention_ids'],'Durable event confused with diagnostic expiry')
        return {'original_owner_policies':8,'new_policy_approval':False,'real_collection_authorization':False,'local_cache_export_bodies':'outside relational DB; purpose-controlled client/temporary domains'}
    check('approved_M007_purposes_deadlines_and_protected_domains',data_policies)
    def status():
        t=read('task_record.json');a=read('acceptance_record.json');need(t['base']==BASE and not t['next_task_started'] and t['actual_people_assigned'] is None,'Scope expanded')
        need(t['DDL']=='not_run' and t['database_or_migration_tests']=='not_run' and t['production_operations']=='not_run','Runtime/production claim invented')
        need(t['independent_human_review']=='not_reviewed' and a['independent_human_review'] is False and not a['runtime_or_release_accepted'],'Human/runtime review self-approved')
        need(a['status'] in {'pending','accepted_by_delegated_assistant'},'Unknown acceptance')
        if a['status']=='accepted_by_delegated_assistant':
            b=a['validation_basis'];path=ROOT/b['path'];need(hashlib.sha256(path.read_bytes()).hexdigest()==b['sha256'] and json.loads(path.read_text('utf-8'))['all_passed'],'Acceptance validation basis drift')
            need(a['reviewer']=='Codex assistant' and not a['blocking_document_findings'],'Acceptance missing delegated reviewer/has blocker')
        return {'delegated_acceptance':a['status'],'APP_pending':6,'risks_open':14,'M009_not_started':True,'real_DDL':'not_run'}
    check('acceptance_delegation_platform_gates_and_stop_scope',status)
    def predecessor():
        d=read('predecessor_merge_record.json');need(d['merged'] and d['merge_sha']==BASE and d['pr']==21 and d['after_merge_checks']['historical_for_this_task'],'Predecessor not exact merged base/historical claim')
        return {'PR21':'merged at live verified base','M007_validation':'historical 18/18, not current rerun'}
    check('live_verified_predecessor_and_historical_evidence_labels',predecessor)
    def protection():
        x=read('protected_workspaces.json');need(x['repositories_checked']==17 and x['original_source_files_checked']==34 and x['content_mtime_HEAD_and_local_status_unchanged'] and not x['changed_workspaces'],'Protected state changed')
        need(x['before_manifest_sha256']==x['after_manifest_sha256'],'Snapshot hashes differ')
        return {'workspaces':17,'tracked_files':x['tracked_files_checked'],'original_source_files':34,'unchanged':True}
    check('protected_existing_workspaces_sources_and_local_state',protection)
    def official():
        d=read('external_sources.json');need(len(d['official_sources'])==4 and not d['new_version_or_dependency_selected'],'Official source/version claim differs')
        need(all(x['url'].startswith('https://www.postgresql.org/docs/17/') and x['checked_on']=='2026-10-18' for x in d['official_sources']),'Primary version-bound provenance missing')
        return {'PostgreSQL17_primary_sources':4,'technical_version_upgrade':False,'DB_execution':False}
    check('official_technical_sources_and_execution_limits',official)
    check('all_repository_json_syntax',lambda:{'json_files':sum(json.loads((ROOT/n).read_text('utf-8-sig')) is not None for n in files if n.endswith('.json'))})
    check('original_18_knowledge_sources_body_and_hashes',lambda:old.check_knowledge_pack(ROOT))
    check('all_local_markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[n for n in files if n not in base or (ROOT/n).read_bytes()!=base[n]['raw']]
    check('changed_files_secret_and_private_data_patterns',lambda:old.check_sensitive_files(ROOT,changed))
    def integrity():
        for args in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*args)
        git('fsck','--full','--no-dangling');return {'whitespace':'passed','git_objects':'passed'}
    check('git_whitespace_and_object_integrity',integrity)
    d={'task':'M0-08','executed_at_utc':datetime.now(timezone.utc).isoformat(),'execution_head':git('rev-parse','HEAD').decode().strip(),'worktree_changes_present':bool(git('status','--porcelain')),'checks':results,'passed':sum(x['status']=='passed' for x in results),'total':len(results),'all_passed':all(x['status']=='passed' for x in results),'limitations':['Source-bound design and isolated relation/catalog/capacity models only','No SQL parser, PostgreSQL DDL/constraints, Alembic migration, real concurrency, authorization, device or recovery tests','No new data purpose/deadline, professional legal approval, production operation or launch acceptance']}
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode());print(json.dumps({k:d[k] for k in ['passed','total','all_passed']}))
    if not d['all_passed']:print(json.dumps([x for x in results if x['status']=='failed'],ensure_ascii=False))
    raise SystemExit(0 if d['all_passed'] else 1)
if __name__=='__main__':main()
