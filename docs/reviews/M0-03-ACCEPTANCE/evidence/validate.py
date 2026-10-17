"""Read-only M0-03 delegated acceptance verification; writes only this run's report."""
from pathlib import Path
import sys, json, hashlib, subprocess, importlib.util, zipfile, platform
from datetime import datetime, timezone
from PIL import Image
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[4]
EV = ROOT / 'docs/reviews/M0-03-ACCEPTANCE/evidence'
BASE = '6c8f401ce9a3282e1e3dc1e9d9988cab7d648f64'
EDITED = {'AGENTS.md','PROJECT_CONTEXT.md','DECISION_LOG.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
PREFIX = 'docs/reviews/M0-03-ACCEPTANCE/'
def raw(p): return (ROOT/p).read_bytes()
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return json.loads(raw(p).decode('utf-8-sig'))
def git(*args): return subprocess.check_output(['git',*args],cwd=ROOT)
spec = importlib.util.spec_from_file_location('legacy_checks', ROOT/'scripts/check_m0_01.py')
checks_mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(checks_mod)
checks=[]
def run(name, fn):
    try:
        result=fn()
        checks.append({'check':name,'passed':True,**(result or {})})
    except Exception as exc:
        checks.append({'check':name,'passed':False,'error':str(exc)})
def inherited(fn):
    result=fn(); assert result['passed'], result
    return result

def preservation():
    base=checks_mod.git_tree(ROOT,BASE)
    for p,v in base.items():
        b=raw(p)
        if p in EDITED-{'CHATGPT_KNOWLEDGE_PACK.md'}:
            assert b.endswith(v['raw']), 'Historical body changed: '+p
        elif p not in EDITED:
            assert b==v['raw'], 'Protected file changed: '+p
    current=set(git('ls-files','--cached','--others','--exclude-standard','-z').decode('utf-8').strip('\0').split('\0'))
    added=current-set(base)
    assert all(p.startswith(PREFIX) for p in added), sorted(added)
    diff=subprocess.run(['git','-c','core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol','diff','--check',BASE],cwd=ROOT,capture_output=True)
    assert diff.returncode==0,(diff.stdout+diff.stderr).decode('utf-8',errors='replace')
    return {'baseline_files':len(base),'unchanged_files':len(base)-len(EDITED),'historical_bodies_preserved':6,
            'allowed_changed_existing':sorted(EDITED),'new_files':sorted(added)}

def images():
    batch=read('docs/design/references/UI_REFERENCE_MANIFEST.json')
    old=read('docs/design/references/sources.json')
    all_images=batch['assets']+old['assets']; assert len(all_images)==38
    rows=[]
    for a in all_images:
        b=raw(a['repository_path']); assert sha(b)==a['sha256'],a['repository_path']
        with Image.open(ROOT/a['repository_path']) as im:
            assert im.size==(a['width_px'],a['height_px']); im.load()
        rows.append({'path':a['repository_path'],'sha256':sha(b),'decoded':True})
    assert all(a['confirmation_status']=='user_confirmed_final' for a in batch['assets'])
    zp=Path(r'D:\suyin\picture.zip')
    assert sha(zp.read_bytes())==batch['input_zip']['zip_sha256']
    with zipfile.ZipFile(zp) as z:
        assert z.testzip() is None
        for a in batch['assets']: assert z.read(a['zip_path'])==raw(a['repository_path'])
        assert len(z.infolist())==37
    return {'image_count':38,'batch_final_confirmations':36,'zip_matching_images':36,'zip_crc_passed':True,'images':rows}

def contrast():
    p=read('docs/reviews/M0-03C/evidence/visual_parameters.json')
    c=read('docs/reviews/M0-03C/evidence/contrast_results.json')
    assert sha(raw('docs/reviews/M0-03C/evidence/visual_parameters.json'))==c['input_sha256']
    assert len(c['pairs'])==32
    def luminance(h):
        v=[int(h[i:i+2],16)/255 for i in (1,3,5)]
        v=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in v]
        return sum(x*w for x,w in zip(v,(.2126,.7152,.0722)))
    ratios=[]
    for row in c['pairs']:
        palette=p['palettes'][row['theme']]
        assert palette[row['foreground']]==row['foreground_hex'] and palette[row['background']]==row['background_hex']
        a,b=sorted((luminance(row['foreground_hex']),luminance(row['background_hex'])))
        ratio=(b+.05)/(a+.05)
        assert abs(ratio-row['ratio_unrounded'])<1e-12
        assert ratio>=row['reference_threshold'] and row['reference_met']
        ratios.append(ratio)
    return {'selected_pairs_passed':32,'minimum_selected_ratio':min(ratios),
            'limitation':'Opaque selected color pairs only; no screenshot sampling, gradient, font, or device compliance claim.'}

def coverage():
    s=read('docs/reviews/M0-03B/evidence/spec_register.json')
    expected={'pages':35,'forms':11,'components':16,'states':30,'roles':8,'image_to_pages':38,'audit_family_to_pages':19}
    for k,n in expected.items(): assert len(s[k])==n,k
    p=read('docs/reviews/M0-03C/evidence/visual_parameters.json')
    assert {k:len(v) for k,v in p['palettes'].items()}=={'light':18,'dark':18}
    assert len(p['metrics'])==23 and len(p['state_tokens'])==30
    assert {r['id'] for r in s['components']}==set(p['component_ids'])
    assert {r['id'] for r in s['states']}==set(p['state_tokens'])
    return {**expected,'themes':2,'color_roles_per_theme':18,'metrics':23}

def acceptance_integrity():
    a=read('docs/reviews/M0-03-ACCEPTANCE/evidence/acceptance_record.json')
    assert a['baseline_main']==BASE
    for p,h in a['input_hashes'].items(): assert sha(raw(p))==h,p
    assert a['review_type']=='delegated_assistant_design_acceptance'
    assert a['independent_human_review'] is False and a['independent_human_reviewer'] is None
    assert a['full_phase_acceptance']=='not_accepted_pending_reusable_assets'
    assert not a['production_assets']['illustrations'] and not a['production_assets']['icons']
    assert a['source_declaration']['tool']=='ChatGPT 图片生成'
    assert a['source_declaration']['generation_record_url'] is None
    assert len(a['visual_review']['current_sample_ids'])==9 and not a['visual_review']['current_all_38_visually_reviewed']
    assert not a['downstream_work_started'] and not a['original_records_rewritten']
    return {'input_hashes_verified':len(a['input_hashes']),'delegated_review_recorded':True,'full_phase_accepted':False,'missing_material_gate_preserved':True}

files=checks_mod.repository_files(ROOT)
for p in ROOT.joinpath(PREFIX).rglob('*'):
    if p.is_file() and p.relative_to(ROOT).as_posix() not in files: files.append(p.relative_to(ROOT).as_posix())
run('baseline_and_historical_preservation',preservation)
run('38_images_decode_hash_and_zip_equality',images)
run('32_selected_contrast_pairs_recalculated',contrast)
run('design_registry_and_parameter_coverage',coverage)
run('delegated_acceptance_and_remaining_gate_integrity',acceptance_integrity)
run('markdown_links_and_anchors',lambda:inherited(lambda:checks_mod.check_markdown_links(ROOT,files)))
run('18_knowledge_source_bodies_and_hashes',lambda:inherited(lambda:checks_mod.check_knowledge_pack(ROOT)))
run('sensitive_file_patterns',lambda:inherited(lambda:checks_mod.check_sensitive_files(ROOT,files)))
report={'task_id':'M0-03-ACCEPTANCE','baseline_main':BASE,'checked_head':git('rev-parse','HEAD').decode().strip(),
 'checked_at_utc':datetime.now(timezone.utc).isoformat(),'status':'passed' if all(c['passed'] for c in checks) else 'failed',
 'checks':checks,'validation_scope':'Document integrity and color mathematics; separate from design judgment and complete phase acceptance.',
 'design_review':'delegated_assistant_design_acceptance','full_phase_acceptance':'not_accepted_pending_reusable_assets',
 'runtime_device_tests':'not_run_reserved_for_later_stages','deployment':'not_run',
 'environment':{'python':sys.version,'platform':platform.platform()},'self_hash_excluded':True,
 'checked_tree':'working files at checked_head plus allowed current changes; validation report itself excluded from self-hashing'}
output = Path(sys.argv[sys.argv.index('--output')+1]) if '--output' in sys.argv else EV/'validation_results.json'
output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'status':report['status'],'checks':len(checks),'failed':[c for c in checks if not c['passed']]},ensure_ascii=False))
raise SystemExit(0 if report['status']=='passed' else 1)
