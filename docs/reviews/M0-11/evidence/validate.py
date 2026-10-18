#!/usr/bin/env python3
"""M0-11 integrity audit. Runtime evidence is not rerun or converted into CI/device approval."""
from pathlib import Path
from datetime import datetime,timezone
import ast,hashlib,json,subprocess,re,sys,tomllib,argparse,io
R=Path(__file__).resolve().parents[4];E=Path(__file__).parent;BASE='5da58110a15d63d506c0c440beaad059aad48fe1';checks=[]
def git(*a):return subprocess.check_output(['git',*a],cwd=R)
def h(b):return hashlib.sha256(b).hexdigest()
def check(name,fn):
 try:info=fn();checks.append(dict(name=name,passed=True,details=info))
 except Exception as e:checks.append(dict(name=name,passed=False,error=str(e)))
def j(n):return json.loads((E/n).read_text('utf8'))
oldnames=[n for n in git('ls-tree','-r','--name-only','-z',BASE).decode().split('\0') if n]
names=[n for n in git('ls-files','--cached','--others','--exclude-standard','-z').decode().split('\0') if n and (R/n).is_file()]
prefix=['AGENTS.md','PROJECT_CONTEXT.md','DECISION_LOG.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','README.md'];allowed=set(prefix+['.gitignore','CHATGPT_KNOWLEDGE_PACK.md'])
def frozen():
 payload=('\n'.join(BASE+':'+n for n in oldnames)+'\n').encode()
 raw=subprocess.run(['git','cat-file','--batch'],cwd=R,input=payload,check=True,capture_output=True).stdout
 reader=io.BytesIO(raw);oldmap={}
 for n in oldnames:
  header=reader.readline().decode().strip().split();assert header[1]=='blob'
  oldmap[n]=reader.read(int(header[2]));assert reader.read(1)==b'\n'
 unchanged=0
 for n in oldnames:
  b=(R/n).read_bytes();old=oldmap[n]
  if n not in allowed:assert b==old,n;unchanged+=1
  elif n in prefix:assert b.endswith(old) and b'M0_11_CURRENT_END' in b[:10000],n
  elif n=='.gitignore':assert b.startswith(old),n
 return {'unchanged_historical_files':unchanged,'preserved_prior_governance_bodies':len(prefix)}
check('frozen_sources_and_prior_governance_bytes',frozen)
def scope():
 roots=('apps/','services/','packages/','tests/','config/','ops/','docs/reviews/M0-11/')
 rootnew={'.gitattributes','.node-version','.npmrc','.python-version','pyproject.toml','uv.lock','package.json','package-lock.json','scripts/dev.ps1','scripts/use-toolchain.ps1'}
 new=[n for n in names if n not in oldnames];assert all(n.startswith(roots) or n in rootnew for n in new)
 assert not any(n.startswith('.github/workflows/') for n in new)
 assert not any(n.endswith(('.apk','.ipa','.exe','.dll','.p12','.pem','.key','.jks','.keystore')) for n in new)
 assert not any(x in n.split('/') for n in new for x in ['node_modules','.venv','.dart_tool','build','.gradle'])
 return {'new_files':len(new),'changed_existing_allowed':len(allowed)}
check('engineering_only_file_scope_and_no_runtime_artifacts',scope)
def json_toml():
 counts={'json':0,'toml':0}
 for n in names:
  if n not in oldnames or n in allowed:
   p=R/n
   if n.endswith('.json'):json.loads(p.read_text('utf8'));counts['json']+=1
   if n.endswith('.toml'):tomllib.loads(p.read_text('utf8'));counts['toml']+=1
 return counts
check('new_json_and_toml_parse',json_toml)
def inputs():
 data=j('toolchain_and_inputs.json')
 for n,digest in data['source_code_sha256'].items():assert h((R/n).read_bytes())==digest,n
 for n,digest in data['lock_sha256'].items():
  # Source EOL normalization is recorded separately; locks are compared canonically when applicable.
  b=(R/n).read_bytes();assert h(b)==digest,n
 assert data['canonical_normalization']['runtime_clean_inputs_match_ignoring_crlf']
 return {'application_and_entry_inputs':len(data['source_code_sha256']),'locks':len(data['lock_sha256'])}
check('final_source_inputs_and_dependency_locks',inputs)
def runtime():
 s=j('execution_summary.json');assert s['verified_command_count']==len(s['verified_commands'])==32
 for name in s['verified_commands']:assert j(name+'.json')['exit_code']==0,name
 assert 'FAILED' not in j('android-native-lock.json')['stdout']
 for k in ['original','clean']:
  a=j('toolchain_and_inputs.json')['apks'][k];assert a['bytes']>0 and len(a['sha256'])==64 and a['device_installation']=='not_run'
 return {'verified_commands':32,'apk_builds':2,'native_device_checks':'not_run'}
check('actual_command_results_and_debug_artifact_records',runtime)
def isolation():
 ids=[]
 for role in ['dev','test']:
  engine=j('linux-'+role+'-engine.json');m=re.search(r'\{"engine_id"[^\n]+',engine['stdout']);d=json.loads(m.group());ids.append(d['engine_id'])
  assert '6 passed' in engine['stdout']
  assert '"real_non_eager_delivery": true' in j('linux-'+role+'-broker-final.json')['stdout']
  out=j('linux-'+role+'-isolation.json')['stdout'];assert '"other_target_reachable": false' in out and '"same_named_volume_reads_own_value":true' in out
  out=j('linux-'+role+'-cleanup.json')['stdout'];assert '"containers_remaining":0' in out and '"task_engine_stopped":true' in out
 assert len(set(ids))==2
 return {'independent_engine_ids':ids,'bidirectional_runtime_isolation':True,'shared_wsl_kernel_and_net_namespace':True,'threat_scope':'not malicious privileged host isolation'}
check('independent_engines_runtime_isolation_and_cleanup',isolation)
def knowledge():
 source=ast.parse((R/'scripts/build_chatgpt_pack.py').read_text('utf8'));paths=next(ast.literal_eval(n.value) for n in source.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SOURCES' for t in n.targets))
 assert len(paths)==18;pack=(R/'CHATGPT_KNOWLEDGE_PACK.md').read_text('utf8')
 for p in paths:
  body=(R/p).read_text('utf8');assert p+' SHA256 前16位: '+h(body.encode())[:16] in pack,p
 assert 'local_scope_ready_ios_native_build_pending' in pack
 return {'source_paths':18,'new_knowledge_source_paths':0}
check('knowledge_index_and_current_scope',knowledge)
def limits():
 s=j('execution_summary.json');assert s['acceptance']=='local_scope_ready_ios_native_build_pending';assert s['independent_human_review']=='not_reviewed'
 t=j('toolchain_and_inputs.json');assert t['ios_native_build']=='not_run' and t['native_device_tests']=='not_run'
 for n in prefix:assert '241' in (R/n).read_text('utf8')[:2500] and '不进入M0-12' in (R/n).read_text('utf8')[:3000]
 assert 'signingConfigs.getByName("debug")' not in (R/'apps/mobile/android/app/build.gradle.kts').read_text('utf8')
 return {'ios_gate':'pending','business_tests':'241 not_run','later_tasks_started':False,'release_signing':'not_configured'}
check('honest_platform_stage_and_signing_gates',limits)
def protection():
 p=j('protected_workspaces.json');assert p['heads_status_content_mtime_unchanged'] and p['original_files']==34 and p['repositories']==21
 q=j('temporary_secret_check.json');assert not q['matching_source_files'] and not q['values_recorded']
 return p
check('other_workspaces_and_original_source_protection',protection)
def secrets():
 patterns=[r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',r'ghp_[A-Za-z0-9]{30,}',r'AKIA[A-Z0-9]{16}',r'sk-[A-Za-z0-9]{32,}']
 for n in names:
  if n in oldnames and n not in allowed:continue
  try:text=(R/n).read_text('utf8')
  except UnicodeDecodeError:continue
  for pat in patterns:assert not re.search(pat,text),n
 return {'actual_secret_patterns_found':0,'ephemeral_probe_values_checked_separately':True}
check('new_and_changed_source_secret_scan',secrets)
def links():
 count=0
 for n in names:
  if not n.endswith('.md') or (n in oldnames and n not in prefix):continue
  text=(R/n).read_text('utf8')
  # For old management files check only new task prefix, preserving old historical link semantics.
  if n in prefix:text=text.split('<!-- M0_11_CURRENT_END -->')[0]
  for target in re.findall(r'\]\(([^)]+)\)',text):
   target=target.strip('<>').split('#')[0]
   if not target or re.match(r'^[a-zA-Z]+:',target):continue
   assert ((R/n).parent/target).exists(),(n,target);count+=1
 return {'new_local_links_resolve':count}
check('current_task_document_links',links)
def diff():
 subprocess.run(['git','-c','core.whitespace=cr-at-eol','diff','--check',BASE],cwd=R,check=True,capture_output=True)
 subprocess.run(['git','fsck','--no-reflogs'],cwd=R,check=True,capture_output=True)
 return {'whitespace':'pass; existing Windows CRLF allowed','git_objects':'pass'}
check('git_whitespace_and_object_integrity',diff)
p=argparse.ArgumentParser();p.add_argument('--output',required=True);a=p.parse_args();out={'task':'M0-11 local engineering integrity','executed_at_utc':datetime.now(timezone.utc).isoformat(),'execution_head':git('rev-parse','HEAD').decode().strip(),'base':BASE,'worktree_changes_present':bool(git('status','--porcelain')),'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'all_passed':all(c['passed'] for c in checks),'task_acceptance':'local_scope_ready_ios_native_build_pending','ios_native_build':'not_run','ci':'not_run'};Path(a.output).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps({k:out[k] for k in ['passed','total','all_passed']}));print(json.dumps([c for c in checks if not c['passed']],ensure_ascii=False));sys.exit(0 if out['all_passed'] else 1)
