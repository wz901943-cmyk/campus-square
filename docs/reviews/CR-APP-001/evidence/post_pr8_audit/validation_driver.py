"""Post-PR8 document audit. Reuses existing checks without modifying them."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, re, subprocess, sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'scripts/check_m0_01.py').is_file())
CR='docs/reviews/CR-APP-001/'
E=ROOT/CR/'evidence/post_pr8_audit'
MAIN='16c060f7b626d6d8a78d030742943c9a9ed145a4'
BRANCH='docs/post-pr8-state-consistency'
sys.path.insert(0,str(ROOT/'scripts'))
import check_m0_01 as old
import check_m0_02 as m0
import check_cr_app_001 as app
import check_cr_app_001_reconcile as rec

def read(p):return json.loads(Path(p).read_text('utf-8'))
def save(p,data):Path(p).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def outcome(**facts):return {'passed':True,'errors':[],**facts}

baseline=read(E/'protection_baseline.json')
VERIFY_ONLY='--verify-only' in sys.argv
DEST=ROOT.parent/'post-pr8-audit-tools/replay' if VERIFY_ONLY else E
DEST.mkdir(parents=True,exist_ok=True)
recorded_generation=read(E/'command_runs.json')['commands'][0] if VERIFY_ONLY else None
if not VERIFY_ONLY and subprocess.run(['git','cat-file','-e','HEAD:'+CR+'evidence/post_pr8_audit/command_runs.json'],cwd=ROOT,capture_output=True).returncode==0:
    raise SystemExit('Refusing to overwrite committed audit evidence; use --verify-only')
allowed=set(baseline['repair_allowlist'])
extra={CR+'POST_PR8_STATE_AUDIT.md'}|{CR+'evidence/post_pr8_audit/'+n for n in
 ('github_start.json','initial_knowledge_failure.json','protection_baseline.json','search_hits.json','current_state.json','validation_driver.py','command_runs.json','validation_results.json')}
commands={'scope':'post-PR8 audit only','entrypoint':[sys.executable,*sys.argv],
 'started_at_utc':datetime.now(timezone.utc).isoformat(),'commands':[],
 'initial_function_check':{'command':'baseline_audit.py invokes existing check_m0_01.check_knowledge_pack',
 'collector_process_exit_code':0,'function_result':'failed','errors':read(E/'initial_knowledge_failure.json')['errors'],
 'note':'A failed function result is preserved; collector exit0 only means the observation was saved'},
 'tool_failures':[
 {'operation':'Read Git blob as JSON','actual':'SyntaxError Unexpected token #; connector had already decoded the blob into text',
 'resolution':'Use text and verify exact Git SHA of all 12 imported blobs','project_file_change':False},
 {'operation':'PowerShell rg with directory/*.md','outer_shell_exit_code':1,'actual':'Windows wildcard path rejected',
 'resolution':'Use rg -g *.md and complete whole repository scan','project_file_change':False},
 {'operation':'Expanded baseline rg search','collector_exit_code':1,'actual':'Look-ahead expression unsupported by default rg regex engine; collector assertion failed',
 'resolution':'Use equivalent supported character alternative on the same verified baseline snapshot','project_file_change':False}],
 'not_run':['reconcile execution','Android/iOS migration reassessment','Flutter/HarmonyOS generation/build','business tests','device/performance tests','store/legal qualification','database migration','deployment','human acceptance']}
commands['verify_only']=VERIFY_ONLY
save(DEST/'command_runs.json',commands)
save(DEST/'validation_results.json',{'task':'post_PR8_governance_audit','status':'in_progress','human_acceptance_status':'not_reviewed'})

def command(argv):
    started=datetime.now(timezone.utc).isoformat()
    env=dict(os.environ,PYTHONIOENCODING='utf-8')
    p=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True)
    result={'argv':argv,'cwd':str(ROOT),'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
      'exit_code':p.returncode,'stdout':p.stdout.decode('utf-8','replace'),'stderr':p.stderr.decode('utf-8','replace')}
    commands['commands'].append(result);save(DEST/'command_runs.json',commands)
    print(json.dumps({'command':argv,'exit_code':p.returncode},ensure_ascii=True),flush=True)
    return p.returncode

if not VERIFY_ONLY and os.environ.get('SOURCE_DATE_EPOCH'):
    raise RuntimeError('SOURCE_DATE_EPOCH is set; stop rather than fabricate a current generation timestamp')
if not VERIFY_ONLY and command([sys.executable,'scripts/build_chatgpt_pack.py'])!=0:
    raise SystemExit('Existing generator failed; stop related changes and inspect command log')
if command([sys.executable,'scripts/check_knowledge.py'])!=0:
    raise SystemExit('Existing knowledge structure check failed')

checks=[]
def run(name,fn):
    start=datetime.now(timezone.utc).isoformat()
    try:r=fn()
    except Exception as ex:r={'passed':False,'errors':[type(ex).__name__+': '+str(ex)]}
    checks.append({'check':name,'started_at_utc':start,**r})
    print(json.dumps({'check':name,'passed':r['passed'],'errors':r.get('errors',[])},ensure_ascii=True),flush=True)

def scope():
    files=old.repository_files(ROOT)
    assert set(baseline['files'])<=set(files),'Original file removed'
    changes={p for p,h in baseline['files'].items() if sha((ROOT/p).read_bytes())!=h}
    assert changes==allowed,(sorted(changes-allowed),sorted(allowed-changes))
    assert set(files)-set(baseline['files'])==extra,sorted(set(files)-set(baseline['files']))
    preserved=0
    for p in allowed-{'CHATGPT_KNOWLEDGE_PACK.md','CHATGPT_PROJECT_INSTRUCTIONS.md','prompts/CODEX_NEW_SESSION.md','prompts/CODEX_M0_START.md'}:
        assert (ROOT/p).read_bytes().endswith(git('show',MAIN+':'+p)),p
        preserved+=1
    assert not any(p.startswith(('apps/','services/','packages/')) for p in changes|extra)
    return outcome(changed_existing=len(changes),new_files=len(extra),unchanged_existing=len(baseline['files'])-len(changes),
      original_bodies_preserved=preserved,protected_artifacts='All pre-existing files outside explicit activity allowlist byte-identical',
      no_existing_checker_generator_or_business_change=True)

def state():
    s=read(E/'current_state.json');start=read(E/'github_start.json')
    assert s['baseline_main']==MAIN==start['main']
    expected={5:'428dd210df0db06ce7f272b3194b8dfb66925d88',6:'b11817290ed7d665cea0a676fcaca0a29582a9de',7:'7f732908a1e54cba6c7bb08c8bd803f2a672b2f3',8:MAIN}
    for p in s['PRs']:
        assert p['merged'] is True and p['state']=='closed' and p['merge_commit_sha']==expected[p['number']]
    assert s['assessment']['human_acceptance_status']=='accepted'
    assert s['assessment']['native_APPROVE_review_created'] is False and start['PR6_reviews']==[]
    assert s['M0_02_status']=='accepted' and s['PR5_merged'] and s['SC_01_06_status']=='approved'
    assert s['stable_REQ_count']==35 and s['former_candidates']=={'P1':11,'P2':3,'pending':0}
    historical=read(ROOT/CR/'evidence/reconcile/pending_decisions.json')
    assert s['pending_decisions']==historical['decisions']
    assert [r['id'] for r in s['pending_decisions']]==[f'APP-DEC-{i:02}' for i in range(1,7)]
    assert all(r['status']=='pending_user_approval' and all(r[k] is None for k in ('approved_by','approved_at','approval_evidence')) for r in s['pending_decisions'])
    assert s['risk_gates']==historical['risk_gates'] and len(s['risk_gates'])==14 and all(r['status']=='open' for r in s['risk_gates'])
    assert s['SC04_replacement_approved'] is False and s['distribution_channels_selected']==[]
    assert s['M0_03_started'] is False and s['client_direction']=={'primary':'Flutter + Dart','initial':['Android','iOS'],'future_third_client':'HarmonyOS','HarmonyOS_development':'not_started'}
    assert s['this_task']['human_acceptance_status']=='not_reviewed'
    assert all(s['this_task'][k] is None for k in ('human_reviewer','human_accepted_at','human_acceptance_evidence','new_PR_merge_authorization','new_PR_ready_authorization','next_stage_authorization'))
    return outcome(PR_5_6_7_8='merged',CR_assessment='accepted',current_task='not_reviewed',APP_pending=6,risk_gates_open=14)

def authority():
    paths=allowed-{'CHATGPT_KNOWLEDGE_PACK.md','CHATGPT_PROJECT_INSTRUCTIONS.md','prompts/CODEX_NEW_SESSION.md','prompts/CODEX_M0_START.md','CHANGELOG.md'}
    for p in paths:
        body=(ROOT/p).read_text('utf-8')
        front=body.split('**下方是各早期',1)[0].split('**以下为本文件原登记',1)[0]
        for token in (MAIN,'accepted','APP-DEC-01～06','HarmonyOS','当前不开发','14','M0-03'):
            assert token in front,(p,token)
        assert 'PR #6/#7/#8 均已合并' in front or all(('PR #'+str(n)+' 已合并') in front for n in (6,7,8)),p
        assert '历史' in body and ('按各原时点' in body or '仅描述当时' in body),p
    for p in ('prompts/CODEX_NEW_SESSION.md','prompts/CODEX_M0_START.md','CHATGPT_PROJECT_INSTRUCTIONS.md'):
        body=(ROOT/p).read_text('utf-8')
        assert 'Flutter + Dart' in body and 'HarmonyOS' in body and '当前不开发' in body,p
        assert '微信小程序项目' not in body and '最小工程骨架计划：微信原生小程序' not in body,p
    return outcome(activity_documents=len(paths),startup_guides=3,old_records='explicit historical boundary',current_stage='governance only')

def coverage():
    ledger=read(E/'search_hits.json'); counts={k:0 for k in ('A','B','C','D')};num=0
    assert ledger['baseline_commit']==MAIN
    A_files=set()
    for p,rows in ledger['files'].items():
        original=git('show',MAIN+':'+p).decode('utf-8').splitlines()
        for line,category,reason,digest in rows:
            assert category in counts and str(reason) in ledger['reasons']
            assert sha(original[line-1].encode())==digest,(p,line)
            counts[category]+=1;num+=1
            if category=='A':A_files.add(p)
            if category=='C':assert sha((ROOT/p).read_bytes())==baseline['files'][p],p
    assert counts==ledger['counts'] and num==ledger['total_hits'] and num>0
    assert A_files<=allowed
    return outcome(hits=num,classifications=counts,all_current_issue_files_repaired=True,all_C_files_unchanged=True,
       historical_reports='VALIDATION_REPORT, RECONCILE_REPORT, HARMONYOS_VALIDATION retained; current report defines their dated scope')

def knowledge_metadata():
    pack=(ROOT/'CHATGPT_KNOWLEDGE_PACK.md').read_text('utf-8')
    assert pack.startswith('# 校园信息广场 · ChatGPT × Codex 知识快照 V1.0\n')
    generation=re.search(r'^- 生成时间（UTC）：(.+)$',pack,re.M)
    head=re.search(r'^- Git HEAD：(.+)$',pack,re.M)
    assert head
    if VERIFY_ONLY:
        assert subprocess.run(['git','merge-base','--is-ancestor',head[1],'HEAD'],cwd=ROOT,capture_output=True).returncode==0
    else:
        assert head[1]==git('rev-parse','HEAD').decode().strip()
    stamp=datetime.fromisoformat(generation[1])
    cmd=recorded_generation if VERIFY_ONLY else commands['commands'][0]
    assert datetime.fromisoformat(cmd['started_at_utc']).replace(microsecond=0)<=stamp<=datetime.fromisoformat(cmd['finished_at_utc'])
    assert '本次没有声称重新运行生成器' not in pack[:pack.index('## 知识源索引')]
    return outcome(generation_head=head[1],generated_at_utc=generation[1],source_count=18,no_manual_cover_as_substitute=True)

def current_json():
    names=old.repository_files(ROOT);count=0
    for p in names:
        if p.endswith('.json'):read(ROOT/p);count+=1
    for name in ('github_start.json','initial_knowledge_failure.json','protection_baseline.json','search_hits.json','current_state.json','command_runs.json','validation_results.json'):
        assert (E/name).is_file()
    return outcome(parsed_json_files=count,new_current_evidence_files=7)

def lineage():
    assert git('branch','--show-current').decode().strip()==BRANCH
    for ref in (MAIN,'b11817290ed7d665cea0a676fcaca0a29582a9de','7f732908a1e54cba6c7bb08c8bd803f2a672b2f3','428dd210df0db06ce7f272b3194b8dfb66925d88','e69aa991fbd5d55562c3781dd1146536804caae3'):
        assert subprocess.run(['git','merge-base','--is-ancestor',ref,'HEAD'],cwd=ROOT,capture_output=True).returncode==0
    for sha_,parents in (
     ('b11817290ed7d665cea0a676fcaca0a29582a9de',['428dd210df0db06ce7f272b3194b8dfb66925d88','203c5462071f643ab4e5950ddf63757acb145bae']),
     ('7f732908a1e54cba6c7bb08c8bd803f2a672b2f3',['b11817290ed7d665cea0a676fcaca0a29582a9de','2323e6f3270a6ab3028bbf4215cff991c868b6c0']),
     (MAIN,['7f732908a1e54cba6c7bb08c8bd803f2a672b2f3','5bf0d02bfa7ac04f273d7f900920382a23d8468b'])):
        assert git('show','-s','--format=%P',sha_).decode().split()==parents
    return outcome(branch=BRANCH,base_main=MAIN,old_merge_history='retained; no new reconcile')

source=Path('D:/suyin/campus_square_v1')
base=old.git_tree(ROOT,old.BASELINE);imported=old.git_tree(ROOT,old.IMPORT)
files=old.repository_files(ROOT)
run('D001_D100_unique_choices_sources_and_PRD',lambda:old.check_decisions(ROOT))
run('34_originals_and_historical_source_registers',lambda:old.check_source_registers(ROOT,source,base,imported))
run('M0_00_original_input_output_audits',lambda:old.check_history(ROOT,source,base,imported))
run('five_Word_CRC_XML_originals',lambda:old.check_word(ROOT,source,base))
run('historical_findings_and_17_risks',lambda:old.check_conflicts(ROOT))
run('Markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
run('historical_JSON_references',lambda:old.check_json_references(ROOT,source,[p for p in files if not p.startswith(CR)]))
run('18_knowledge_bodies_indices_and_hashes',lambda:old.check_knowledge_pack(ROOT))
run('sensitive_patterns_text_and_Word',lambda:old.check_sensitive_files(ROOT,files))
run('CR_100_impact_rows_S_P_M_sources',app.impacts_check)
run('CR_historical_authorization_exact_blob',app.approval_check)
run('CR_official_source_status_and_gaps',app.sources_check)
run('CR_raw_input_hash_manifest',app.input_check)
run('CR_JSON_syntax',lambda:app.json_check(files))
run('CR_historical_performance_and_milestones',app.task_check)
run('M0_02_35_stable_REQ',lambda:m0.check_requirements(ROOT))
run('M0_02_six_approved_scope_policies',lambda:m0.check_approved_scope(ROOT))
run('M0_02_human_acceptance_and_separate_gates',lambda:m0.check_gates(ROOT))
run('current_entire_file_scope_and_protection',scope)
run('current_main_PR_acceptance_APP_and_14_risks',state)
run('current_cross_document_and_client_authority',authority)
run('all_search_hits_disposition_and_protected_C_records',coverage)
run('actual_snapshot_generation_metadata',knowledge_metadata)
run('all_JSON_parse_and_current_evidence_structure',current_json)
run('independent_branch_and_preserved_merge_lineage',lineage)

for args in (['git','-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol','diff','--check'],
             ['git','-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol','diff','--check',MAIN],
             ['git','fsck','--full','--no-dangling']):
    command(args)
commands['finished_at_utc']=datetime.now(timezone.utc).isoformat();save(DEST/'command_runs.json',commands)
report={'task':'post_PR8_governance_audit','baseline_main':MAIN,'branch':BRANCH,'checked_out_head':git('rev-parse','HEAD').decode().strip(),
 'checked_at_utc':datetime.now(timezone.utc).isoformat(),'driver_sha256':sha(Path(__file__).read_bytes()),
 'status':'passed' if all(r['passed'] for r in checks) and all(c['exit_code']==0 for c in commands['commands']) else 'failed',
 'group_count':len(checks),'checks':checks,'failed_checks':[r['check'] for r in checks if not r['passed']],
 'not_applicable':[
 {'check':'old CR scope/branch/HEAD exact-merge guard','reason':'Bound to old PR6 branch and original reconciliation HEAD; this authorized independent post-PR8 audit instead protects all205 baseline files and preserved merge ancestors'},
 {'check':'old reconcile current_states/activity_authority/source_manifest','reason':'Those checks describe immutable original not_reviewed/open snapshots; do not apply them as current accepted/merged status or rewrite original evidence. Current assertions and regenerated 18-source check executed separately'},
 {'check':'reconcile negative suite','reason':'No existing validator or policy implementation changed; not a new reconciliation'}],
 'not_run':commands['not_run'],'human_acceptance_status':'not_reviewed',
 'limitations':['Document/provenance consistency only; not business/device/performance/legal or human acceptance.',
 'Word originals unchanged, no rendering; static ChatGPT attachments not uploaded; official sources not re-researched.']}
# Keep complete observations locally, with compact group facts in the review artifact.
full=DEST/'validation_full.json' if VERIFY_ONLY else ROOT.parent/'post-pr8-audit-tools/validation_full.json';save(full,report)
fullhash=sha(full.read_bytes())
for c in report['checks']:
    for k,v in list(c.items()):
        if k!='errors' and isinstance(v,(dict,list)) and len(json.dumps(v,ensure_ascii=False))>1200:
            c[k]={'count':len(v),'sha256_of_json':sha(json.dumps(v,ensure_ascii=False,sort_keys=True).encode()),'details':'full local observations'}
report['full_result_details']={'local_file':str(full),'raw_sha256':fullhash}
save(DEST/'validation_results.json',report)
print(json.dumps({'status':report['status'],'groups':len(checks),'failed_checks':report['failed_checks']},ensure_ascii=True))
raise SystemExit(0 if report['status']=='passed' else 1)
