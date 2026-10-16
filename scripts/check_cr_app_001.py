#!/usr/bin/env python3
"""CR-APP-001 documentation/provenance checks only. No business or device tests."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, platform, re, subprocess, sys
import check_m0_01 as old
import check_cr_app_001_reconcile as reconcile

ROOT=Path(__file__).resolve().parents[1]
DIR=Path('docs/reviews/CR-APP-001')
E=DIR/'evidence'
HISTORICAL_MAIN='9d58836f5fc08e9040b6cb9fa86cccec72de55bc'
MAIN='428dd210df0db06ce7f272b3194b8dfb66925d88'
PR5='a6f191f6d7f752a6fdca531bd63e4c36f305d6fd'
BRANCH='docs/cr-app-001-flutter-impact'
ACTIVE={'AGENTS.md','PROJECT_CONTEXT.md','DECISION_LOG.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','README.md','SYNC_POLICY.md','CHATGPT_KNOWLEDGE_PACK.md'}
def read(p): return json.loads((ROOT/p).read_text('utf-8'))
def digest(b): return hashlib.sha256(b).hexdigest()
def outcome(errors,**facts): return {'passed':not errors,'errors':errors,**facts}
def need(v,msg,errors):
    if not v: errors.append(msg)

def scope_check(base):
    errors=[]; protected=[]; changes=[]
    for path,obj in base.items():
        file=ROOT/path
        need(file.is_file(),'baseline deleted: '+path,errors)
        if not file.is_file(): continue
        raw=file.read_bytes()
        if path in ACTIVE:
            if raw!=obj['raw']: changes.append(path)
            if path!='CHATGPT_KNOWLEDGE_PACK.md':
                need(obj['raw'] in raw,'original activity bytes overwritten: '+path,errors)
        else:
            need(raw==obj['raw'],'protected baseline changed: '+path,errors)
            protected.append({'path':path,'sha256':digest(raw),'unchanged':raw==obj['raw']})
    files=old.repository_files(ROOT)
    changed=[p for p in files if p not in base or (ROOT/p).read_bytes()!=base[p]['raw']]
    for p in changed:
        need(p in ACTIVE or p.startswith(DIR.as_posix()+'/') or p in {'scripts/check_cr_app_001.py','scripts/check_cr_app_001_reconcile.py'},'outside assessment allowlist: '+p,errors)
    need(old.git(ROOT,'branch','--show-current').stdout.decode().strip()==BRANCH,'wrong branch',errors)
    lineage=reconcile.merge_lineage(ROOT)
    need(lineage['passed'],'latest main missing from exact ordinary merge lineage',errors)
    need(not any((ROOT/p).suffix in {'.dart','.kt','.swift'} or p.startswith(('apps/','services/','packages/')) for p in changed),'business/project files introduced',errors)
    for args in [[],['--cached'],[MAIN]]:
        p=old.git(ROOT,'-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol','diff','--check',*args,check=False)
        need(p.returncode==0,'whitespace failed '+str(args),errors)
    return outcome(errors,baseline_file_count=len(base),protected_file_count=len(protected),protected_files=protected,activity_changes=changes,changed_files=changed)

def impacts_check():
    errors=[]; data=read(E/'decision_impacts.json'); rows=data['decisions']
    matrix=(ROOT/'docs/requirements/DECISION_MATRIX.md').read_text('utf-8').splitlines()
    source=(ROOT/'docs/requirements/SOURCE_EVIDENCE.md').read_text('utf-8').splitlines()
    doc=(ROOT/DIR/'DECISION_IMPACT_MATRIX.md').read_text('utf-8')
    ids=[f'D{i:03}' for i in range(1,101)]
    need([r['decision_id'] for r in rows]==ids,'100 contiguous unique impacts required',errors)
    need(re.findall(r'^\| (D\d{3}) ',doc,re.M)==ids,'Markdown impact rows differ',errors)
    from collections import Counter
    need(dict(Counter(t for r in rows for t in r['classifications']))==data['tag_counts'],'tag counts differ',errors)
    for row in rows:
        a,b=row['source_refs']; n=a['start_line']; start=b['start_line']; end=b['end_line']
        parts=[v.strip() for v in matrix[n-1].split('|')[1:-1]]
        need(parts[0]==row['decision_id'] and parts[2]==row['original_choice'] and parts[4]==row['original_source_messages'] and parts[5]==row['original_priority'] and parts[8]==row['original_stage'],'source choice/S/P/M mismatch '+row['decision_id'],errors)
        need(source[start-1].startswith('## '+row['decision_id']+' ') and 1<=start<=end<=len(source),'bad source section '+row['decision_id'],errors)
        need(row['impact'] in doc and row['future_acceptance'] in doc,'narrative/JSON divergence '+row['decision_id'],errors)
        need(bool(row['classifications']) and set(row['classifications'])<={'可复用','不适用','必须修改','待用户决定'},'bad impact tags',errors)
        need(row['implementation_status']=='not_started' and row['business_validation_status']=='not_run','overstated implementation '+row['decision_id'],errors)
    return outcome(errors,decision_count=len(rows),source_spans_checked=len(rows)*2,tag_counts=data['tag_counts'])

def approval_check():
    errors=[]; auth=read(E/'authorization_record.json'); prior=read(E/'m0_02_scope_approval.json'); snap=read(E/'repository_snapshot.json')
    raw=(ROOT/E/'m0_02_scope_approval.json').read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    need(blob==auth['pr5_input']['git_blob_sha'],'PR5 approval copy not exact remote blob',errors)
    need(auth['platform_direction_status']==auth['m0_02_scope_status']=='approved','user approvals regressed',errors)
    need(prior['approved_decision_ids']==[f'SC-{i:02}' for i in range(1,7)] and prior['approval_status']=='approved','six scope approvals absent',errors)
    need(len(prior['original_candidate_ids'])==14,'14 prior candidates not preserved',errors)
    need(prior['approved_at'] is None and prior['evidence_url'] is None and not prior['original_chatgpt_messages_independently_accessed'],'invented original approval evidence',errors)
    # This saved initial assessment event is immutable historical evidence.
    # Current accepted/merged facts are checked separately against latest main.
    need(snap['base_main_sha']==HISTORICAL_MAIN and snap['pr5']['head_sha']==PR5 and snap['pr5']['state']=='open' and snap['pr5']['draft'] and not snap['pr5']['merged'],'historical baseline/PR5 snapshot differs',errors)
    need(snap['pr5_reviews']['reviews']==[] and snap['pr5_comments']['comments']==[],'snapshot approval evidence differs',errors)
    need(auth['assessment_human_acceptance_status']==auth['m0_02_human_acceptance_status']=='not_reviewed' and auth['human_reviewer'] is None and auth['human_accepted_at'] is None,'human approval invented',errors)
    return outcome(errors,approval_blob=blob,scope_approvals=6,original_candidates=14,historical_main=HISTORICAL_MAIN,historical_pr5_state='open/draft/unmerged',historical_human_acceptance='not_reviewed')

def sources_check():
    errors=[]; ledger=read(E/'official_sources.json'); rows=ledger['sources']
    need(len(rows)==15 and len({r['id'] for r in rows})==15,'15 official source records required',errors)
    domains=('miit.gov.cn','cac.gov.cn','developer.apple.com','developer.android.com','docs.flutter.dev')
    from urllib.parse import urlsplit
    for r in rows:
        domain=urlsplit(r['url']).hostname or ''
        need(any(domain==d or domain.endswith('.'+d) for d in domains),'nonprimary official source '+r['id'],errors)
        need(bool(r['locator']) and r['checked_on']=='2026-10-16' and r['product_satisfaction_status']=='not_verified','source status/locator missing '+r['id'],errors)
    need(len(ledger['failed_or_partial'])>=5 and bool(ledger['unverified']),'unread/unverified gaps erased',errors)
    return outcome(errors,official_records=len(rows),unread_or_partial=len(ledger['failed_or_partial']),limitation='Offline traceability audit of actual web research notes; not a live URL sweep or legal compliance certificate.')

def task_check():
    errors=[]; task=read(E/'task_record.json')
    need(task['task_id']=='CR-APP-001' and task['branch']==BRANCH and task['baseline_main']==HISTORICAL_MAIN,'historical task identity differs',errors)
    need(task['documentation_status']=='completed' and task['implementation_status']=='not_applicable' and task['deployment_status']=='not_run','task state overstated',errors)
    need(task['human_acceptance_status']=='not_reviewed' and all(task[k] is None for k in ['human_reviewer','human_accepted_at','human_acceptance_evidence']),'human state invented',errors)
    need(task['downstream_started'] is False and task['business_tests']=='not_run' and task['device_profile']=='not_run','downstream/test state overstated',errors)
    ui=(ROOT/DIR/'UI_PERFORMANCE_ACCEPTANCE.md').read_text('utf-8')
    for token in ['60 FPS','16.67','Profile','低端安卓','图片列表','减少动态效果','macOS','Xcode','待APP-DEC-05确认']:
        need(token in ui,'performance requirement missing '+token,errors)
    plan=(ROOT/DIR/'MILESTONE_AND_DOCUMENT_PLAN.md').read_text('utf-8')
    for n in range(16): need(f'M0-{n:02}' in plan,'M0 task omitted',errors)
    for n in range(1,7): need(f'M{n}' in plan,'milestone omitted',errors)
    return outcome(errors,human_acceptance='not_reviewed',business_tests='not_run',profile='not_run',milestones='M0-00..15 and M1..M6 assessed')

def input_check():
    errors=[]; data=read(E/'source_manifest.json'); checked=0
    for row in data['inputs']:
        if row['layer']=='main_git': raw=old.git(ROOT,'show',HISTORICAL_MAIN+':'+row['path']).stdout
        elif row['layer']=='pr5_git': raw=old.git(ROOT,'show',PR5+':'+row['path']).stdout
        else: raw=Path(row['source_file']).read_bytes()
        need(digest(raw)==row['sha256'],'input hash changed '+row['input_id'],errors); checked+=1
    return outcome(errors,input_records=checked,hash_convention='SHA256 of raw bytes; distinct from normalized knowledge hashes')

def json_check(files):
    errors=[]; count=0
    for name in files:
        if name.startswith(DIR.as_posix()+'/') and name.endswith('.json'):
            try: read(name); count+=1
            except (ValueError,OSError): errors.append('invalid or unreadable JSON: '+name)
    need(count>=9,'CR evidence inventory incomplete',errors)
    return outcome(errors,cr_json_files=count,reference_conventions='Git-versioned input paths checked against exact objects; current-document source spans checked separately; inaccessible workspace records are observations.')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source-root',type=Path,required=True)
    parser.add_argument('--output',type=Path,default=E/'reconcile/validation_results.json')
    parser.add_argument('--negative-output',type=Path,default=E/'reconcile/negative_probes.json')
    args=parser.parse_args(); start=datetime.now(timezone.utc).isoformat(); checks=[]
    source=args.source_root.resolve(strict=True)
    def run(name,fn):
        try: r=fn()
        except Exception as ex: r=outcome([type(ex).__name__+': '+str(ex)[:200]])
        checks.append({'check':name,**r})
    base=old.git_tree(ROOT,old.BASELINE); imported=old.git_tree(ROOT,old.IMPORT); current=old.git_tree(ROOT,MAIN)
    files=old.repository_files(ROOT)
    # Historical generic validation keeps its original inputs and never rewrites results.
    run('original_100D_S_and_PRD_traceability',lambda:old.check_decisions(ROOT))
    run('34_originals_first_import_and_58_historical_sources',lambda:old.check_source_registers(ROOT,source,base,imported))
    run('24_inputs_9_outputs_M0_00_history',lambda:old.check_history(ROOT,source,base,imported))
    run('main_baseline_protection_scope_and_whitespace',lambda:scope_check(current))
    run('five_Word_CRC_XML_and_missing_UI_provenance',lambda:old.check_word(ROOT,source,base))
    run('historical_findings_and_17_risks_preserved',lambda:old.check_conflicts(ROOT))
    run('repository_Markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    # Existing JSON checker is scoped to historical declarations: operational snapshots
    # deliberately record inaccessible workspace paths, not assertions they exist.
    run('historical_JSON_paths_and_source_spans',lambda:old.check_json_references(ROOT,source,[p for p in files if not p.startswith(DIR.as_posix()+'/')]))
    run('18_knowledge_source_hashes_and_bodies',lambda:old.check_knowledge_pack(ROOT))
    run('sensitive_patterns_all_text_and_Word_XML',lambda:old.check_sensitive_files(ROOT,files))
    run('100_migration_rows_choices_S_P_M_and_source_spans',impacts_check)
    run('historical_approvals_and_exact_initial_PR5_input_blob',approval_check)
    run('official_source_status_and_access_gaps',sources_check)
    run('raw_input_hash_manifest',input_check)
    run('all_CR_JSON_syntax_and_contextual_references',lambda:json_check(files))
    run('historical_independent_states_performance_and_stage_coverage',task_check)
    negative=reconcile.run_checks(ROOT,source,run)
    report={'schema':'cr-app-001-validation-v1','task_id':'CR-APP-001','status':'passed' if all(c['passed'] for c in checks) else 'failed','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'command':[sys.executable,*sys.argv],'cwd':str(ROOT),'environment':{'python':sys.version,'platform':platform.platform(),'git':old.git(ROOT,'--version').stdout.decode().strip()},'checks':checks,'failed_checks':[c['check'] for c in checks if not c['passed']],'not_run':['business six-layer tests','Flutter generation/build','iOS macOS build','real-device Profile','push/login/share integration','database migration','store submission','deployment'],'human_acceptance':'not_reviewed','limitations':['Document/provenance consistency is not semantic proof, business acceptance, performance acceptance or legal qualification.','External rules verified separately with official web sources; no complete URL reachability sweep.','Operational inaccessible paths are observations, not false positive missing-document links.','Original Word unchanged; no layout rendering.']}
    report.update(task_id='CR-APP-001-RECONCILE',baseline_main=MAIN,PR6_start=reconcile.START,
                  historical_main=HISTORICAL_MAIN,checked_out_head=old.git(ROOT,'rev-parse','HEAD').stdout.decode().strip(),
                  negative_probe_count=negative['probe_count'],negative_probes_passed=negative['passed'])
    target=args.output if args.output.is_absolute() else ROOT/args.output
    negative_target=args.negative_output if args.negative_output.is_absolute() else ROOT/args.negative_output
    for output,value in ((target,report),(negative_target,negative)):
        # Protect every previously committed evidence object, including failures.
        if output.is_relative_to(ROOT):
            rel=output.relative_to(ROOT).as_posix()
            if old.git(ROOT,'cat-file','-e',reconcile.START+':'+rel,check=False).returncode==0 or old.git(ROOT,'cat-file','-e',MAIN+':'+rel,check=False).returncode==0:
                raise ValueError('Refusing to overwrite pre-reconciliation evidence: '+rel)
            if not output.resolve().is_relative_to((ROOT/E/'reconcile').resolve()):
                raise ValueError('New repository outputs must stay in CR reconciliation evidence')
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'status':report['status'],'groups':len(checks),'failed_checks':report['failed_checks'],'output':str(target)},ensure_ascii=True))
    return 0 if report['status']=='passed' else 1

if __name__=='__main__': raise SystemExit(main())
