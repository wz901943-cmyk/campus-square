"""Read-only M0-04 delivery checks; no business or phase acceptance implied."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,importlib.util,json,re,subprocess,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
BASE='c6b03d4a213ec7a994672ce668189a6510178e47'
EV=ROOT/'docs/reviews/M0-04/evidence'
ACTIVE={'AGENTS.md','PROJECT_CONTEXT.md','DECISION_LOG.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
def git(*argv):return subprocess.check_output(['git',*argv],cwd=ROOT)
def read(path):return json.loads(path.read_text('utf-8'))
def need(ok,message):
    if not ok:raise ValueError(message)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    out=args.output.resolve()
    if out.is_relative_to(ROOT):need(out==EV/'validation_results.json','Refuse to overwrite historical/source files')
    spec=importlib.util.spec_from_file_location('original_m001_checks',ROOT/'scripts/check_m0_01.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    base=old.git_tree(ROOT,BASE)
    files=sorted(x.decode('utf-8') for x in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if x)
    checks=[]
    def check(name,fn):
        try:
            details=fn() or {}
            if isinstance(details,dict) and 'passed' in details:need(details['passed'],'Original check returned failed')
            checks.append(dict(name=name,status='passed',details=details))
        except Exception as exc:checks.append(dict(name=name,status='failed',error=repr(exc)))
    def scope():
        changed=[]
        for p,v in base.items():
            need((ROOT/p).is_file(),'Missing baseline file: '+p)
            if (ROOT/p).read_bytes()!=v['raw']:changed.append(p)
        need(set(changed)==ACTIVE,'Unexpected old-file changes: '+str(changed))
        for p in ACTIVE-{'CHATGPT_KNOWLEDGE_PACK.md'}:need((ROOT/p).read_bytes().endswith(base[p]['raw']),'Historical body modified: '+p)
        new=sorted(set(files)-set(base))
        need(all(p.startswith('docs/reviews/M0-04/') for p in new),'Out-of-scope new file')
        need(all(Path(p).suffix in {'.md','.json','.txt','.py'} for p in new),'Binary/application/lock file outside evidence text boundary')
        return dict(baseline_files=len(base),unchanged_baseline_files=len(base)-len(changed),changed_old_files=changed,new_files=new,historical_activity_bodies_preserved=6)
    check('scope_and_frozen_historical_bytes',scope)
    def syntax():
        paths=[p for p in files if p.endswith('.json')]
        for p in paths:read(ROOT/p)
        return dict(json_files=len(paths))
    check('repository_json_syntax',syntax)
    check('original_18_knowledge_sources',lambda:old.check_knowledge_pack(ROOT))
    check('original_markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[p for p in files if p not in base or (ROOT/p).read_bytes()!=base[p]['raw']]
    check('original_sensitive_pattern_scan',lambda:old.check_sensitive_files(ROOT,changed))
    def gates():
        p=read(ROOT/'docs/reviews/CR-APP-001/evidence/reconcile/pending_decisions.json')
        need(len(p['decisions'])==6 and all(d['status']=='pending_user_approval' and all(d[k] is None for k in ['approved_by','approved_at','approval_evidence']) for d in p['decisions']),'Platform choices self-approved')
        need(len(p['risk_gates'])==14 and all(x['status']=='open' for x in p['risk_gates']),'Risk gate closed')
        need(p['SC04_replacement_approved'] is False and p['chosen_distribution_channels']==[],'Distribution or sharing replacement chosen')
        batch=read(ROOT/'docs/design/references/UI_REFERENCE_MANIFEST.json')
        need(len(batch['assets'])==36 and all(x['confirmation_status']=='user_confirmed_final' for x in batch['assets']),'Final image confirmation changed')
        task=read(EV/'task_record.json')
        need(task['human_acceptance_status']=='not_reviewed' and all(task[k] is None for k in ['accepted_by','accepted_at','acceptance_evidence']),'Task self-accepted')
        need(task['M0_03_acceptance']=='not_accepted' and not task['next_stage_authorized'],'Stage boundary lost')
        need(task['business_implementation']=='not_started' and task['business_tests']=='not_run','Business completion invented')
        return dict(platform_pending=6,open_risks=14,final_batch_images=36,human_acceptance='not_reviewed',M0_03='not_accepted')
    check('product_platform_visual_and_human_gates',gates)
    def params():
        obj=read(EV/'parameter_register.json');rows=obj['parameters'];need(len(rows)==37,'Parameter count changed')
        need(len({x['id'] for x in rows})==len(rows),'Duplicate parameters')
        for row in rows:
            need(all(k in row for k in ['unit','source','rationale','status','decision_maker','downstream_dependencies']),'Missing parameter provenance')
            need(row['approved_by'] is None and row['approved_at'] is None and row['approval_evidence'] is None,'Proposal reported as owner-approved')
        need(not obj['production_policy_approved'],'Policy self-approved')
        return dict(parameters=len(rows),counting=obj['counting'])
    check('parameter_units_sources_status_and_pending_rules',params)
    def probes():
        record=read(EV/'probe_results.json');backend=record['backend'];admin=record['admin']
        need(backend['synthetic_data_only'],'Probe data boundary missing')
        required=['python_exact_runtime_and_stable_dependency_set','single_school_schema_and_security_negative_cases','fastapi_pydantic_httpx_compatibility','celery_json_eager_import_compatibility','python_unicode_scalar_examples']
        for name in required:need(any(x['name']==name and x['status']=='passed' for x in backend['results']),'Missing successful minimal probe: '+name)
        config=next(x for x in backend['results'] if x['name']=='single_school_schema_and_security_negative_cases')
        need(config['details']['negative_cases']==28 and all(x['rejected'] for x in config['details']['cases']),'Config guard negative cases not confirmed')
        need(all(x['status']=='passed' for x in admin['results']),'Admin minimal probe failed')
        need(record['unrun']['Flutter_Android_iOS']=='not_run' and record['unrun']['Linux_Redis_Celery_delivery']=='not_run','Unrun platform/worker work reported passed')
        pg=[x for x in backend['results'] if x['name']=='postgresql_psycopg_sqlalchemy_chinese_substring']
        if pg:
            need(pg[0]['status']=='passed' and len(pg[0]['details']['cases'])==6,'SQL probe failed')
            need(any(x['name']=='temporary_postgresql_shutdown' and x['status']=='passed' for x in backend['results']),'Temporary DB shutdown unconfirmed')
        else:need(record['database_gate_status']=='blocked_environment','Absent SQL probe not recorded as blocked')
        return dict(config_negative_cases=28,backend_results={x['name']:x['status'] for x in backend['results']},admin_results={x['name']:x['status'] for x in admin['results']},database_gate_status=record['database_gate_status'])
    check('real_probes_scopes_and_unrun_items',probes)
    def lock_evidence():
        manifest=read(EV/'probe_lock_manifest.json')
        for item in manifest['files']:
            path=ROOT/item['repository_path'];need(hashlib.sha256(path.read_bytes()).hexdigest()==item['sha256'],'Lock evidence hash mismatch')
        need(manifest['application_locks_created'] is False,'Probe locks confused with application locks')
        uv=(EV/'probe_uv.lock.txt').read_text('utf-8');need('5.7.0b1' not in uv and 'name = "kombu"' in uv,'Pre-release remains in final lock')
        return dict(probe_text_evidence_files=len(manifest['files']),application_locks_created=False)
    check('actual_probe_locks_and_no_application_lock_claim',lock_evidence)
    def git_checks():
        for argv in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*argv)
        git('fsck','--full','--no-dangling')
        need(git('branch','--show-current').decode().strip()=='docs/m0-04-technical-baseline','Unexpected branch')
        return dict(diff_checks=3,fsck='passed',head=git('rev-parse','HEAD').decode().strip())
    check('git_integrity_whitespace_and_branch',git_checks)
    result=dict(observed_at_utc=datetime.now(timezone.utc).isoformat(),head=git('rev-parse','HEAD').decode().strip(),base=BASE,passed=sum(x['status']=='passed' for x in checks),total=len(checks),checks=checks,notice='Documentation, provenance and bounded technical-probe checks only; not business tests or human acceptance.')
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
    raise SystemExit(0 if result['passed']==result['total'] else 1)
if __name__=='__main__':main()
