"""Verify final M0-03 delegated design acceptance without rewriting historical reports."""
from pathlib import Path
from PIL import Image
import sys,json,hashlib,subprocess,importlib.util,zipfile,platform
from datetime import datetime,timezone
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
EV=ROOT/'docs/reviews/M0-03-ACCEPTANCE/evidence'
BASE='9bbe66f2cd00591acd4955dffe147db50c4850d7'
EDITED={'AGENTS.md','PROJECT_CONTEXT.md','DECISION_LOG.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md','docs/reviews/M0-03-ACCEPTANCE/README.md'}
PREFIXES=('docs/design/assets/v1/','docs/reviews/M0-03-ACCEPTANCE/')
def sha(b):return hashlib.sha256(b).hexdigest()
def raw(p):return (ROOT/p).read_bytes()
def read(p):return json.loads(raw(p).decode('utf-8-sig'))
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
spec=importlib.util.spec_from_file_location('generic_checks',ROOT/'scripts/check_m0_01.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
output=Path(sys.argv[sys.argv.index('--output')+1]) if '--output' in sys.argv else EV/'final_validation.json'
output.write_text(json.dumps({'status':'running'})+'\n',encoding='utf-8')
checks=[]
def run(name,fn):
 try: checks.append({'check':name,'passed':True,**(fn() or {})})
 except Exception as e:checks.append({'check':name,'passed':False,'error':str(e)})
def inherited(fn):
 d=fn();assert d['passed'],d;return d
files=git('ls-files','--cached','--others','--exclude-standard','-z').decode('utf-8').strip('\0').split('\0')

def preservation():
 old=g.git_tree(ROOT,BASE)
 for p,v in old.items():
  b=raw(p)
  if p in EDITED-{'CHATGPT_KNOWLEDGE_PACK.md'}:assert b.endswith(v['raw']),'Historical suffix changed: '+p
  elif p not in EDITED:assert b==v['raw'],'Protected file changed: '+p
 added=set(files)-set(old);assert all(p.startswith(PREFIXES) for p in added),sorted(added)
 assert not any(p.endswith(('.ttf','.otf','.woff','.woff2','.dart','.tsx','.vue')) for p in added)
 result=subprocess.run(['git','-c','core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol','diff','--check',BASE],cwd=ROOT,capture_output=True)
 assert result.returncode==0,(result.stdout+result.stderr).decode('utf-8',errors='replace')
 return {'baseline_files':len(old),'unchanged_existing_files':len(old)-len(EDITED),'historical_suffixes_preserved':len(EDITED)-1,'changed_existing_allowlist':sorted(EDITED),'new_file_count':len(added)}

def assets():
 m=read('docs/design/assets/v1/manifest.json');assert len(m['items'])==m['total']==47
 assert sum(x['kind']=='icon' for x in m['items'])==46 and sum(x['kind']=='illustration' for x in m['items'])==1
 assert len({x['id'] for x in m['items']})==len({x['sha256'] for x in m['items']})==47
 pngs=list((ROOT/'docs/design/assets/v1').rglob('*.png'));assert len(pngs)==47
 for x in m['items']:
  assert sha(raw(x['repository_path']))==x['sha256'],x['id']
  assert sha(raw(x['prompt_path']))==x['prompt_sha256'],x['id']+' prompt'
  assert sha(raw(x['source_reference']))==x['source_sha256'],x['id']+' source'
  with Image.open(ROOT/x['repository_path']) as im:
   im.load();assert im.mode=='RGBA' and im.format=='PNG';assert im.size==(x['width'],x['height'])
   a=im.getchannel('A');h=a.histogram();assert h[0]>0 and sum(h[250:])>0
   assert all(a.getpixel(xy)==0 for xy in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]),x['id']+' corners'
 assert m['use_basis']['input_rights_independent_legal_clearance'] is False
 assert not m['use_basis']['third_party_asset_library_or_font_files_added']
 return {'icons':46,'ordinary_bunny_illustrations':1,'alpha_pngs_verified':47,'prompts_verified':47,'source_and_output_hashes_verified':47,'bundled_fonts':0}

def local_sources():
 snapshot=read('docs/reviews/M0-03-ACCEPTANCE/evidence/asset_input_snapshot.json')
 for p,d in snapshot['inputs'].items():
  source=Path(p);assert sha(source.read_bytes())==d['sha256'],p;assert source.stat().st_mtime_ns==d['mtime_ns'],p+' mtime'
 return {'unchanged_local_files_and_mtimes':len(snapshot['inputs'])}

def originals():
 a=read('docs/design/references/UI_REFERENCE_MANIFEST.json');b=read('docs/design/references/sources.json')
 refs=a['assets']+b['assets'];assert len(refs)==38
 for x in refs:
  assert sha(raw(x['repository_path']))==x['sha256']
  with Image.open(ROOT/x['repository_path']) as im:im.load();assert im.size==(x['width_px'],x['height_px'])
 zp=Path(r'D:\suyin\picture.zip');assert sha(zp.read_bytes())==a['input_zip']['zip_sha256']
 with zipfile.ZipFile(zp) as z:
  assert z.testzip() is None
  for x in a['assets']:assert z.read(x['zip_path'])==raw(x['repository_path'])
 assert all(x['confirmation_status']=='user_confirmed_final' for x in a['assets'])
 return {'references':38,'final_owner_confirmed_batch':36,'zip_crc_and_36_byte_matches':True}

def design():
 s=read('docs/reviews/M0-03B/evidence/spec_register.json');p=read('docs/reviews/M0-03C/evidence/visual_parameters.json');c=read('docs/reviews/M0-03C/evidence/contrast_results.json')
 expected={'pages':35,'forms':11,'components':16,'states':30,'roles':8,'image_to_pages':38,'audit_family_to_pages':19}
 for k,v in expected.items():assert len(s[k])==v,k
 assert {k:len(v) for k,v in p['palettes'].items()}=={'light':18,'dark':18} and len(p['metrics'])==23
 assert set(p['component_ids'])=={x['id'] for x in s['components']} and set(p['state_tokens'])=={x['id'] for x in s['states']}
 assert c['input_sha256']==sha(raw('docs/reviews/M0-03C/evidence/visual_parameters.json')) and len(c['pairs'])==32
 def lum(h):
  v=[int(h[i:i+2],16)/255 for i in (1,3,5)];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
  return sum(vv*w for vv,w in zip(v,(.2126,.7152,.0722)))
 for x in c['pairs']:
  palette=p['palettes'][x['theme']];assert palette[x['foreground']]==x['foreground_hex'] and palette[x['background']]==x['background_hex']
  a,b=sorted((lum(x['foreground_hex']),lum(x['background_hex'])));ratio=(b+.05)/(a+.05)
  assert abs(ratio-x['ratio_unrounded'])<1e-12 and ratio>=x['reference_threshold'] and x['reference_met']
 return {**expected,'themes':2,'color_roles_per_theme':18,'metrics':23,'selected_contrast_pairs_recomputed':32,'runtime_accessibility':'not_run'}

def acceptance():
 a=read('docs/reviews/M0-03-ACCEPTANCE/evidence/final_acceptance.json');m=read('docs/design/assets/v1/manifest.json')
 assert a['full_phase_acceptance']=='accepted_by_delegated_assistant'
 assert not a['independent_human_review'] and a['independent_human_reviewer'] is None
 assert a['authorization']['quote']=='M0-03你帮我验收了吧'
 assert a['asset_manifest_sha256']==sha(raw(a['asset_manifest']))
 assert len(a['gates'])==8 and a['gates'][-1]['status']=='accepted_by_delegated_assistant'
 assert a['other_gates']['APP_pending']==6 and a['other_gates']['risks_open']==14
 assert a['other_gates']['M0_05']=='not_started' and a['other_gates']['PR18']=='open_draft_not_merged'
 assert len(read('docs/reviews/M0-03C/evidence/product_approval.json')['approved_items'])==3
 bunny=next(x for x in m['items'] if x['kind']=='illustration');assert bunny['user_individual_sample_approval'] and not bunny['exclusive_mascot_or_interactive_character']
 historical=read('docs/reviews/M0-03-ACCEPTANCE/evidence/historical_local_catalog_validation.json');assert historical['status']=='passed' and historical['icons_loaded']==46
 return {'design_phase_acceptance':'accepted_by_delegated_assistant','independent_human_review':False,'APP_pending':6,'risks_open':14,'UIC_product_approvals_retained':3,'full_M0_acceptance':'not_granted','runtime_deployment':'not_run','PR_merge':'not_performed','historical_gallery_results_not_claimed_as_rerun':True}

run('prior_PR_head_and_historical_preservation',preservation)
run('47_independent_assets_alpha_prompts_and_provenance',assets)
run('94_local_asset_and_prompt_inputs_unmodified',local_sources)
run('38_originals_and_36_zip_matches',originals)
run('design_coverage_and_32_contrast_recalculations',design)
run('delegated_acceptance_and_other_gates_separation',acceptance)
run('all_markdown_links_and_anchors',lambda:inherited(lambda:g.check_markdown_links(ROOT,files)))
run('18_knowledge_source_bodies_and_hashes',lambda:inherited(lambda:g.check_knowledge_pack(ROOT)))
run('sensitive_file_patterns',lambda:inherited(lambda:g.check_sensitive_files(ROOT,files)))
report={'task_id':'M0-03-FINAL-DELEGATED-ACCEPTANCE','baseline_previous_pr_head':BASE,'checked_head':git('rev-parse','HEAD').decode().strip(),
 'checked_at_utc':datetime.now(timezone.utc).isoformat(),'status':'passed' if all(c['passed'] for c in checks) else 'failed','checks':checks,
 'validation_scope':'Asset integrity, document coverage/preservation, color mathematics and acceptance-record consistency; design judgment is separately attributed to delegated assistant.',
 'full_phase_acceptance':'accepted_by_delegated_assistant','independent_human_review':False,'business_runtime_device_tests':'not_run_reserved_for_implementation','deployment':'not_run',
 'environment':{'python':sys.version,'platform':platform.platform()},'self_hash_excluded':True,'checked_tree':'Current checked_head plus allowed working changes; report does not self-hash.'}
output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'status':report['status'],'checks':len(checks),'failed':[x for x in checks if not x['passed']]},ensure_ascii=False))
raise SystemExit(0 if report['status']=='passed' else 1)
