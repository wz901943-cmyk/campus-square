"""PR9 post-merge document verification; existing checkers remain unchanged.

Generation writes only the new task evidence and derived knowledge pack.
--verify-only writes outside the checkout and asserts tracked bytes/mtime stable.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, os, re, subprocess, sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'scripts/check_m0_01.py').is_file())
E=ROOT/'docs/sync/evidence/post_pr9_20261017'
MAIN='9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8'
BRANCH='docs/post-pr9-status-sync'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'scripts'))
import check_m0_01 as old
import check_m0_02 as m0
import check_cr_app_001 as app

def now():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(Path(p).read_text('utf-8'))
def save(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def good(**facts):return {'passed':True,'errors':[],**facts}

parser=argparse.ArgumentParser()
parser.add_argument('--verify-only',action='store_true')
parser.add_argument('--output-dir',type=Path)
args=parser.parse_args()
if args.verify_only:
    assert args.output_dir,'Read-only replay requires an explicit external output directory'
    DEST=args.output_dir.resolve()
    assert not DEST.is_relative_to(ROOT.resolve()),'Refuse output inside checkout'
else:
    assert args.output_dir is None
    committed=subprocess.run(['git','cat-file','-e','HEAD:docs/sync/evidence/post_pr9_20261017/command_runs.json'],cwd=ROOT,capture_output=True)
    assert committed.returncode!=0,'Refuse overwrite of committed evidence; use --verify-only'
    assert not os.environ.get('SOURCE_DATE_EPOCH'),'Do not override real generation time'
    DEST=E
assert not (DEST/'command_runs.json').exists(),'Refuse overwriting a prior attempt; preserve and use a fresh external replay directory'
DEST.mkdir(parents=True,exist_ok=True)
baseline=read(E/'baseline.json')
start=read(E/'github_start.json')

def snapshot():
    names=git('ls-files','-z').split(b'\0')
    return {p.decode():{'sha256':sha((ROOT/p.decode()).read_bytes()),'mtime_ns':(ROOT/p.decode()).stat().st_mtime_ns} for p in names if p}
initial={'head':git('rev-parse','HEAD').decode().strip(),'status':git('status','--porcelain=v1').decode(),'tracked':snapshot()}
commands={'task':'POST-PR9-STATUS-SYNC','entrypoint':[sys.executable,*sys.argv],'started_at_utc':now(),'verify_only':args.verify_only,'baseline_main':MAIN,'commands':[],
 'non_validation_observations':[{'operation':'Initial repository discovery at D:/suyin','actual':'git reported not a git repository; no changes made','resolution':'Read existing task checkout, initialize separate task repository'},{'operation':'Initial fetch_commit tool arguments','actual':'INVALID_ARGUMENT: commit_sha missing','resolution':'Used commit_sha; fresh ref, merge, tree, PR and files read successfully'},{'operation':'Query merge object before import','actual':'git cat-file could not get object info','resolution':'Import signed live object in separate checkout, verify its exact SHA and all 214 blobs'}],
 'not_run':['business six-layer tests','Flutter/Dart/Android/iOS/HarmonyOS builds','device/performance tests','store qualification','database migration','deployment','human acceptance','ChatGPT attachment upload','all external URL HTTP probes','old task-specific CLI and reconcile negative suites']}
save(DEST/'command_runs.json',commands)
save(DEST/'validation_results.json',{'status':'in_progress','human_acceptance_status':'not_reviewed'})

def command(argv):
    begin=now()
    p=subprocess.run(argv,cwd=ROOT,env=dict(os.environ,PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1'),capture_output=True)
    r={'argv':argv,'cwd':str(ROOT),'started_at_utc':begin,'finished_at_utc':now(),'exit_code':p.returncode,'stdout':p.stdout.decode('utf-8','replace'),'stderr':p.stderr.decode('utf-8','replace')}
    commands['commands'].append(r);save(DEST/'command_runs.json',commands)
    print(json.dumps({'command':argv,'exit_code':p.returncode}),flush=True)
    return r

checks=[]
def check(name,fn):
    begin=now()
    try:r=fn()
    except Exception as ex:r={'passed':False,'errors':[type(ex).__name__+': '+str(ex)]}
    checks.append({'check':name,'started_at_utc':begin,'finished_at_utc':now(),**r})
    save(DEST/'validation_results.json',{'status':'in_progress','checks':checks,'human_acceptance_status':'not_reviewed'})
    print(json.dumps({'check':name,'passed':r['passed'],'errors':r.get('errors',[])},ensure_ascii=True),flush=True)

if not args.verify_only:
    c=command([sys.executable,'-X','utf8','scripts/build_chatgpt_pack.py'])
    if c['exit_code']:
        save(DEST/'validation_results.json',{'status':'failed','failure':'original generator failed; publishing stopped','commands':commands})
        raise SystemExit(c['exit_code'])
c=command([sys.executable,'-X','utf8','scripts/check_knowledge.py'])
if c['exit_code']:
    save(DEST/'validation_results.json',{'status':'failed','failure':'original structure checker failed; publishing stopped','commands':commands})
    raise SystemExit(c['exit_code'])

def scope():
    files=set(old.repository_files(ROOT));previous=set(baseline['verified_files'])
    allowed=set(baseline['allowed_existing_changes'])
    assert previous<=files,'Original file removed'
    changes={p for p,h in baseline['verified_files'].items() if sha((ROOT/p).read_bytes())!=h['sha256']}
    assert changes==allowed,{'extra':sorted(changes-allowed),'missing':sorted(allowed-changes)}
    assert files-previous==set(baseline['new_files']),{'new':sorted(files-previous)}
    for p in allowed-{'CHATGPT_KNOWLEDGE_PACK.md'}:
        assert (ROOT/p).read_bytes().endswith(git('show',MAIN+':'+p)),p
    assert not any(p.startswith(('apps/','services/','packages/','ops/')) for p in changes|set(baseline['new_files']))
    assert all((ROOT/p).read_bytes()==git('show',MAIN+':'+p) for p in previous if p.startswith('scripts/'))
    return good(baseline_files=len(previous),changed_existing=len(changes),new_files=len(files-previous),unchanged_existing=len(previous-changes),original_bodies_preserved=len(allowed)-1,changed_files=sorted(changes|set(baseline['new_files'])),no_business_or_existing_checker_changes=True)

def lineage():
    assert git('branch','--show-current').decode().strip()==BRANCH
    parents=git('show','-s','--format=%P',MAIN).decode().split()
    assert parents==['16c060f7b626d6d8a78d030742943c9a9ed145a4','89c5e2f38348cc79cc279a4a1e8941dbd4b77c0a']
    assert git('rev-parse',MAIN+'^{tree}').decode().strip()==git('rev-parse',parents[1]+'^{tree}').decode().strip()==start['main_tree']['sha']
    assert subprocess.run(['git','merge-base','--is-ancestor',MAIN,'HEAD'],cwd=ROOT,capture_output=True).returncode==0
    if args.verify_only:
        assert initial['status']=='','Replay requires clean final checkout'
        actual=set(git('diff','--name-only',MAIN,'HEAD').decode().splitlines())
        assert actual==set(baseline['allowed_existing_changes'])|set(baseline['new_files'])
    return good(baseline_main=MAIN,parents=parents,checked_out_head=initial['head'],ordinary_merge_and_reviewed_tree=True)

def state():
    s=read(E/'current_state.json');pr=start['pr9']
    assert start['main_ref']['object']['sha']==start['merge_commit']['sha']==s['baseline_main']==MAIN
    assert pr['state']=='closed' and pr['merged'] and pr['base']['ref']=='main' and pr['merge_commit_sha']==MAIN
    assert len(start['pr9_files'])==pr['changed_files']==30
    assert {f['filename'] for f in start['pr9_files']}==set(git('diff','--name-only',MAIN+'^1',MAIN+'^2').decode().splitlines())
    assert not start['main_tree']['truncated']
    rows={x['path']:x['sha'] for x in start['main_tree']['tree'] if x['type']=='blob'}
    assert rows=={p:v['git_blob'] for p,v in baseline['verified_files'].items()}
    assert s['human_acceptance_status']=='not_reviewed' and s['human_reviewer'] is None and s['next_task_authorization'] is None
    pending=read(ROOT/'docs/reviews/CR-APP-001/evidence/reconcile/pending_decisions.json')
    assert len(pending['decisions'])==6 and all(d['status']=='pending_user_approval' and d['approved_by'] is None and d['approved_at'] is None and d['approval_evidence'] is None for d in pending['decisions'])
    gates=pending['risk_gates'] if 'risk_gates' in pending else pending['risk_statuses'] if 'risk_statuses' in pending else pending['risks']
    assert len(gates)==14 and all(x['status']=='open' for x in gates)
    return good(pr9_merged=True,main_matches_handoff=True,live_baseline_blobs=len(rows),pending_decisions=6,open_risk_gates=14,no_human_acceptance_inferred=True)

def authority():
    paths=set(baseline['allowed_existing_changes'])-{'CHATGPT_KNOWLEDGE_PACK.md'}
    for p in paths:
        old_bytes=git('show',MAIN+':'+p)
        prefix=(ROOT/p).read_bytes()[:-len(old_bytes)].decode()
        assert 'PR #9' in prefix and MAIN in prefix,p
        assert ('历史' in prefix or '此前' in prefix or '以下旧指令' in prefix),p
    return good(activity_headers_checked=len(paths),dated_historical_boundary=True,distinct_draft_task=True)

def metadata():
    text=(ROOT/'CHATGPT_KNOWLEDGE_PACK.md').read_text('utf-8')
    head=re.search(r'^- Git HEAD：(.+)$',text,re.M)[1]
    stamp=re.search(r'^- 生成时间（UTC）：(.+)$',text,re.M)[1]
    generation=read(E/'command_runs.json')['commands'][0] if args.verify_only else commands['commands'][0]
    assert generation['argv'][-1]=='scripts/build_chatgpt_pack.py' and generation['exit_code']==0
    assert head==MAIN
    assert datetime.fromisoformat(generation['started_at_utc']).replace(microsecond=0)<=datetime.fromisoformat(stamp)<=datetime.fromisoformat(generation['finished_at_utc'])
    assert text.startswith('# 校园信息广场 · ChatGPT × Codex 知识快照 V1.0\n')
    return good(generation_head=head,generated_at_utc=stamp,generation_is_baseline_not_final_commit=True)

def json_syntax():
    files=[p for p in old.repository_files(ROOT) if p.endswith('.json')]
    for p in files:read(ROOT/p)
    return good(parsed_json_files=len(files))

source=Path('D:/suyin/campus_square_v1')
historical=old.git_tree(ROOT,old.BASELINE);imported=old.git_tree(ROOT,old.IMPORT)
files=old.repository_files(ROOT)
for name,fn in [
 ('D001_D100_source_matrix_PRD',lambda:old.check_decisions(ROOT)),
 ('34_originals_historical_registers',lambda:old.check_source_registers(ROOT,source,historical,imported)),
 ('M0_00_input_output_history',lambda:old.check_history(ROOT,source,historical,imported)),
 ('five_Word_CRC_XML_bytes',lambda:old.check_word(ROOT,source,historical)),
 ('historical_findings_17_risks',lambda:old.check_conflicts(ROOT)),
 ('Markdown_local_links_anchors',lambda:old.check_markdown_links(ROOT,files)),
 ('historical_JSON_paths_source_spans',lambda:old.check_json_references(ROOT,source,[p for p in files if not p.startswith('docs/reviews/CR-APP-001/')])),
 ('18_knowledge_sources_index_bodies_hashes',lambda:old.check_knowledge_pack(ROOT)),
 ('sensitive_patterns_text_Word_XML',lambda:old.check_sensitive_files(ROOT,files)),
 ('CR_100_impact_rows',app.impacts_check),
 ('CR_historical_authorization',app.approval_check),
 ('CR_official_status_and_gaps',app.sources_check),
 ('CR_raw_input_manifest',app.input_check),
 ('CR_performance_milestone_history',app.task_check),
 ('M0_02_35_stable_REQ',lambda:m0.check_requirements(ROOT)),
 ('M0_02_six_scope_policies',lambda:m0.check_approved_scope(ROOT)),
 ('M0_02_separate_human_gates',lambda:m0.check_gates(ROOT)),
 ('current_entire_file_scope_history_preservation',scope),
 ('current_independent_branch_and_PR9_merge_lineage',lineage),
 ('current_live_GitHub_evidence_pending_risks',state),
 ('current_authority_and_historical_boundaries',authority),
 ('original_generation_timestamp_and_HEAD',metadata),
 ('all_JSON_syntax',json_syntax)]:check(name,fn)

for extra in ([],['--cached'],[MAIN]):
    command(['git','-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol','diff','--check',*extra])
command(['git','fsck','--full','--no-dangling'])
if args.verify_only:
    final={'head':git('rev-parse','HEAD').decode().strip(),'status':git('status','--porcelain=v1').decode(),'tracked':snapshot()}
    check('final_committed_bytes_mtime_HEAD_status_readonly',lambda:good(tracked_files=len(final['tracked']),head=final['head'],clean=True) if final==initial and final['status']=='' else {'passed':False,'errors':['Read-only snapshot changed or checkout dirty']})
    save(DEST/'readonly_snapshot.json',{'before':initial,'after':final,'equal':final==initial})
commands['finished_at_utc']=now();save(DEST/'command_runs.json',commands)
report={'task':'POST-PR9-STATUS-SYNC','status':'passed' if all(x['passed'] for x in checks) and all(x['exit_code']==0 for x in commands['commands']) else 'failed','checked_at_utc':now(),'baseline_main':MAIN,'branch':BRANCH,'checked_out_head':initial['head'],'driver_sha256':sha(Path(__file__).read_bytes()),'verify_only':args.verify_only,'group_count':len(checks),'checks':checks,'failed_checks':[x['check'] for x in checks if not x['passed']],'not_run':commands['not_run'],'human_acceptance_status':'not_reviewed','limitations':['Documentation/provenance consistency, not business/device/performance/deployment/store acceptance.','Old fixed task-specific CLI assertions not applicable; unchanged functions reused, full current baseline protected.','Generation mode records precommit state; final commit must be independently replayed.']}
save(DEST/'validation_results.json',report)
print(json.dumps({'status':report['status'],'groups':len(checks),'failed_checks':report['failed_checks']}))
raise SystemExit(0 if report['status']=='passed' else 1)
