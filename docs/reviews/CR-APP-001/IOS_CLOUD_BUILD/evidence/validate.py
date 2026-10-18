"""Document/governance validation only. No iOS build, device, signing or release."""
from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import urlparse
import argparse, hashlib, importlib.util, json, platform, subprocess, sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[5];EV=Path(__file__).resolve().parent
BASE='9d8a0da94077c7423efd05ab311cd48669b21ece'
PREFIX='docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/'
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def read(n):return json.loads((EV/n).read_text('utf-8'))
def need(ok,message):
 if not ok:raise ValueError(message)
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
 spec=importlib.util.spec_from_file_location('source_checks',ROOT/'scripts/check_m0_01.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
 sync=read('active_sync_paths.json')['files'];allowed=set(sync)|{'CHATGPT_KNOWLEDGE_PACK.md'}
 baseline={}
 for item in git('ls-tree','-r','-z',BASE).split(b'\0'):
  if item:
   meta,path=item.split(b'\t',1);baseline[path.decode('utf-8')]=meta.decode().split()[2]
 files=sorted(set(n.decode('utf-8') for n in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if n))
 changed=[]
 for n in files:
  raw=(ROOT/n).read_bytes();sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
  if baseline.get(n)!=sha:changed.append(n)
 checks=[]
 def check(name,fn):
  try:
   result=fn()
   if isinstance(result,dict) and result.get('passed') is False:raise ValueError(json.dumps(result,ensure_ascii=False))
   checks.append({'name':name,'status':'passed','actual':result})
  except Exception as exc:checks.append({'name':name,'status':'failed','error':str(exc)})
 def scope():
  need(all((ROOT/n).is_file() for n in baseline),'Baseline deletion')
  need(all(n in allowed or n.startswith(PREFIX) for n in changed),'Unrelated change')
  need(all(n in baseline or (n.startswith(PREFIX) and Path(n).suffix in {'.md','.json','.py'}) for n in files),'New runtime/configuration')
  need(set(n for n in changed if n in baseline)==allowed,'Active sync set mismatch')
  return {'baseline_files':len(baseline),'modified_active':len(allowed),'unchanged_baseline':len(baseline)-len(allowed),'changed_total':len(changed)}
 check('exact_main_baseline_and_minimal_document_only_scope',scope)
 def history():
  for n in sync:
   oldraw=git('show',BASE+':'+n);raw=(ROOT/n).read_bytes()
   need(raw.endswith(oldraw) and raw!=oldraw,'Historical body overwritten: '+n)
   prefix=raw[:-len(oldraw)].decode()
   need(prefix.count('IOS_CLOUD_BUILD_20261018_CURRENT_END')==1,'Invalid prefix marker')
  for s in read('source_register.json')['sources']:
   need(hashlib.sha256(git('show',BASE+':'+s['path'])).hexdigest()==s['baseline_sha256'],'Source hash mismatch')
  return {'complete_old_body_preserved':len(sync),'baseline_sources':len(read('source_register.json')['sources'])}
 check('active_prefixes_and_exact_historical_source_hashes',history)
 d=read('owner_direction.json')
 def owner():
  need(d['id']=='APP-DEC-05' and d['aggregate_status']=='pending_user_approval','APP-DEC-05 fully approved')
  need(d['confirmation_scope']=='build_resource_direction_only' and d['build_resource_direction']['status']=='approved','Direction approval missing')
  need(d['build_resource_direction']['value']=='cloud_macos_xcode_first','Confirmed direction lost')
  need(d['confirmed_by']=='current_user' and d['confirmed_on']=='2026-10-18','Owner evidence wrong')
  need(d['original_message_timestamp'] is None and d['original_message_url'] is None,'Invented approval timestamp')
  need(all(v is None for v in d['pending_subitems'].values()),'Unapproved parameter selected')
  need(d['device_facts']=={'windows_laptop':True,'iphone_owned':True,'ipad_owned':True,'mac_owned':False,'models':None,'os_versions':None,'udids':None},'Device facts/unknowns changed')
  return {'approved':'resource direction only','remaining_subitems':len(d['pending_subitems'])}
 check('owner_confirmation_and_remaining_pending_subitems',owner)
 def boundaries():
  need(d['human_acceptance']=='not_reviewed' and d['reviewer'] is None and d['reviewed_at'] is None,'Self acceptance')
  need(not any(d['operations'].values()),'Unapproved operation marked executed')
  expected={**{f'APP-DEC-{i:02}':'pending_user_approval' for i in [1,2,3,4,6]},'APP-DEC-07':'approved_platform_planning_only'}
  need(d['other_decisions']==expected,'Other APP decisions changed')
  need(all(not read('preflight.json').get('m'+x,'').startswith('complete') for x in ['0_11','1']),'Stage overclaim')
  return {'operations_not_executed':list(d['operations']),'human_acceptance':'not_reviewed'}
 check('other_decisions_human_gate_and_no_real_operations',boundaries)
 def frozen():
  for n in baseline:
   if n not in allowed:
    raw=(ROOT/n).read_bytes()
    need(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==baseline[n],'Frozen/unrelated baseline changed: '+n)
  impact=read('impact_register.json')
  need(impact['external_gaps']=='all_20_open' and impact['contract_gaps']=='all_3_open' and impact['platform_risks']=='all_14_open','Gap closed')
  return {'original_D_SC_policy_UI_and_machine_history':'all unchanged','external_gaps':20,'contract_gaps':3,'platform_risks':14}
 check('frozen_requirements_and_all_original_machine_evidence',frozen)
 def official():
  rows=read('official_sources.json')['sources'];need(len(rows)==26 and len({r['id'] for r in rows})==26,'Source register incomplete')
  for row in rows:
   url=row['url'];host=urlparse(url).hostname
   need(host in {'codemagic.io','docs.codemagic.io','docs.github.com','docs.flutter.dev','developer.apple.com','github.com'},'Non-primary source')
   if host=='github.com':need('/actions/runner-images/' in url,'Non-official GitHub source')
   need(row['runtime_verified'] is False and row['verified_documentation_fact'],'Runtime/source overclaim')
  return {'official_documentation_sources':len(rows),'account_and_runtime_verified':False}
 check('primary_official_sources_not_runtime_results',official)
 def route():
  cmp=(EV.parent/'PROVIDER_COMPARISON.md').read_text('utf-8');plan=(EV.parent/'LOW_COST_PLAN.md').read_text('utf-8')
  for value in ['Codemagic','GitHub Actions','500','2000','0.095','0.062','Xcode Cloud','签名','保留','候选']:
   need(value in cmp,'Comparison missing '+value)
  for value in ['simulator','no-codesign','Personal Team','TestFlight','iPad','Profile','额度耗尽','暂停','另','not_run']:
   need(value in plan,'Future route missing '+value)
  need('当前无会员' not in cmp,'Unverified membership status asserted')
  return {'unsigned_signed_IPA_device_release_states':'separate','future_routes':'present; not executed'}
 check('comparison_cost_and_future_device_route_boundaries',route)
 check('18_knowledge_source_bodies_and_hashes',lambda:old.check_knowledge_pack(ROOT))
 check('all_markdown_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
 def jsonsyntax():
  count=0
  for n in files:
   if n.endswith('.json'):json.loads((ROOT/n).read_text('utf-8-sig'));count+=1
  return {'json_files':count}
 check('all_repository_JSON_syntax',jsonsyntax)
 check('changed_file_secret_and_private_patterns',lambda:old.check_sensitive_files(ROOT,changed))
 def integrity():
  for a in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*a)
  git('fsck','--full','--no-dangling')
  return {'whitespace':'passed','git_objects':'passed'}
 check('whitespace_and_git_object_integrity',integrity)
 result={'task':'APP-DEC-05 cloud iOS direction','executed_at_utc':datetime.now(timezone.utc).isoformat(),'execution_head':git('rev-parse','HEAD').decode().strip(),'base':BASE,'worktree_changes_present':bool(git('status','--porcelain')),'environment':{'python':sys.version,'platform':platform.platform(),'git':git('--version').decode().strip()},'checks':checks,'passed':sum(c['status']=='passed' for c in checks),'total':len(checks),'all_passed':all(c['status']=='passed' for c in checks),'changed_files':changed,'human_acceptance':'not_reviewed','real_cloud_builds':'not_run','real_device_tests':'not_run','signing':'not_run','deployment':'not_run','limitations':['Document/governance checks only; no real Flutter/Xcode/cloud/Apple/device/signing run','Source pages were browsed in this task; validator does not re-fetch public URLs or account balances','Historical stage validators are preserved and not relabeled as applicable current checks','This report excludes its own future hash; exact committed HEAD validation is stored separately']}
 args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'passed':result['passed'],'total':result['total'],'all_passed':result['all_passed'],'failed':[c['name'] for c in checks if c['status']=='failed']}))
 return 0 if result['all_passed'] else 1
if __name__=='__main__':raise SystemExit(main())
