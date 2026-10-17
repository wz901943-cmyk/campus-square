#!/usr/bin/env python3
"""Read-only M0-03C checks. Only explicit --output is written.

Document/identity/math checks are not product self-approval, runtime testing,
material clearance, visual acceptance or full phase acceptance.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import argparse,hashlib,importlib.util,io,json,re,subprocess,sys,zipfile
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4];EV=Path('docs/reviews/M0-03C/evidence')
BASE='edff736d212379f7b393d31a4b228a8b593e408d'
ALLOWED={'AGENTS.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','DECISION_LOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
DESIGN='docs/design/M0_03C_VISUAL_PARAMETER_CANDIDATES.md'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*a):return subprocess.check_output(['git',*a],cwd=ROOT)
def read(p):return json.loads((ROOT/p).read_text('utf-8'))
def need(ok,reason):
    if not ok:raise ValueError(reason)
def lum(c):
    v=[int(c[i:i+2],16)/255 for i in (1,3,5)];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
    return sum(x*w for x,w in zip(v,[.2126,.7152,.0722]))
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--source-zip',type=Path,default=ROOT.parent/'picture.zip');parser.add_argument('--command-log',type=Path)
    parser.add_argument('--allow-merge-checkout',action='store_true');args=parser.parse_args();out=args.output.resolve()
    if out.is_relative_to(ROOT):need(out==(ROOT/EV/'validation_results.json').resolve(),'Refuse to overwrite source/history')
    started=datetime.now(timezone.utc).isoformat()
    modspec=importlib.util.spec_from_file_location('original_checks',ROOT/'scripts/check_m0_01.py');old=importlib.util.module_from_spec(modspec);modspec.loader.exec_module(old)
    base=old.git_tree(ROOT,BASE);files=sorted(set(p.decode('utf-8') for p in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if p));files=[p for p in files if (ROOT/p).is_file()]
    theme=read(EV/'visual_parameters.json');contrast=read(EV/'contrast_results.json');assets=read(EV/'asset_inventory.json')
    approval=read(EV/'product_approval.json');stage=read(EV/'stage_exit.json');task=read(EV/'task_record.json');review=read(EV/'review_record.json')
    batch=read('docs/design/references/UI_REFERENCE_MANIFEST.json');prior=read('docs/design/references/sources.json');bspec=read('docs/reviews/M0-03B/evidence/spec_register.json')
    checks=[]
    def run(name,fn):
        try:
            d=fn() or {};status=d.pop('status','passed')
            if 'passed' in d:status='passed' if d.pop('passed') else 'failed'
            checks.append(dict(name=name,status=status,**d))
        except Exception as e:checks.append(dict(name=name,status='failed',error_type=type(e).__name__,error=str(e)))
    def scope():
        changed=[]
        for p,v in base.items():
            need((ROOT/p).is_file(),'Missing baseline file: '+p)
            if (ROOT/p).read_bytes()!=v['raw']:changed.append(p)
        need(set(changed)==ALLOWED,'Unexpected baseline changes: '+str(changed))
        for p in ALLOWED-{'CHATGPT_KNOWLEDGE_PACK.md'}:need((ROOT/p).read_bytes().endswith(base[p]['raw']),'Historical body changed: '+p)
        new=sorted(set(files)-set(base));need(all(p==DESIGN or p.startswith('docs/reviews/M0-03C/') for p in new),'New file outside scope')
        need([p for p in new if p.endswith('.py')]==['docs/reviews/M0-03C/evidence/validate.py'],'Unexpected executable')
        need(all(Path(p).suffix in {'.md','.json','.txt','.py'} for p in new),'New bitmap/implementation binary')
        return dict(baseline_files=len(base),unchanged_baseline_files=len(base)-len(changed),changed_baseline_files=sorted(changed),new_files=new,historical_bodies_preserved=5)
    run('scope_frozen_sources_and_all_historical_bytes',scope)
    def syntax():
        js=[p for p in files if p.endswith('.json')]
        for p in js:read(p)
        return dict(json_files=len(js))
    run('repository_json_syntax',syntax)
    run('original_18_source_pack_index_body_hash',lambda:old.check_knowledge_pack(ROOT))
    run('original_markdown_local_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[p for p in files if p not in base or (ROOT/p).read_bytes()!=base[p]['raw']]
    run('original_sensitive_pattern_scan_changed_files',lambda:old.check_sensitive_files(ROOT,changed))
    def images():
        from PIL import Image
        originals=batch['assets']+prior['assets'];need(len(batch['assets'])==36 and len(prior['assets'])==2,'38 original denominator differs');formats=Counter()
        for a in originals:
            p=a['repository_path'];raw=(ROOT/p).read_bytes();need(sha(raw)==a['sha256'] and len(raw)==a['size_bytes'] and raw==base[p]['raw'],'Original image hash/size/main identity differs')
            with Image.open(io.BytesIO(raw)) as im:need(im.size==(a['width_px'],a['height_px']) and im.format==a['format'],'Metadata differs');im.verify()
            with Image.open(io.BytesIO(raw)) as im:im.load();need(getattr(im,'n_frames',1)==1,'Unexpected image animation')
            formats[a['format']]+=1
        found={p.relative_to(ROOT).as_posix() for p in (ROOT/'docs/design/references').rglob('*') if p.suffix.lower() in {'.png','.jpg','.jpeg'}}
        need(found=={a['repository_path'] for a in originals},'Unindexed reference image')
        return dict(images=38,metadata_hash_and_full_decode=38,formats=dict(formats))
    run('all_38_original_image_hash_metadata_full_decode',images)
    def zipcheck():
        if not args.source_zip.is_file():return dict(status='not_run',reason='Original ZIP unavailable')
        raw=args.source_zip.read_bytes();need(sha(raw)==batch['input_zip']['zip_sha256'],'ZIP hash differs')
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            need(z.testzip() is None and len(z.infolist())==37,'ZIP CRC/entry count differs')
            need(sum(not i.is_dir() for i in z.infolist())==36,'ZIP file count differs')
            for a in batch['assets']:need(z.read(a['zip_path'])==(ROOT/a['repository_path']).read_bytes(),'ZIP image identity differs: '+a['id'])
        need(assets['source_zip']['sha256']==sha(raw) and assets['source_zip']['independent_materials_or_license_files']==0,'ZIP inventory differs')
        return dict(entries=37,crc_all_passed=True,byte_equal_images=36)
    run('source_zip_crc_and_36_image_byte_identities',zipcheck)
    def gates():
        need(all(a['confirmation_status']=='user_confirmed_final' for a in batch['assets']),'Image final status changed')
        need(all(a['detailed_visual_acceptance_status']=='not_reviewed' for a in prior['assets']),'Original visual acceptance changed')
        need(prior['archive_delivery_human_acceptance_status']=='not_reviewed' and all(prior[k] is None for k in ['accepted_by','accepted_at','acceptance_evidence']),'Old archive self-approved')
        a=batch['archive_delivery'];need(a['human_acceptance_status']=='not_reviewed' and all(a[k] is None for k in ['reviewer','accepted_at','acceptance_evidence']),'Batch archive self-approved')
        p=read('docs/reviews/CR-APP-001/evidence/reconcile/pending_decisions.json')
        need(len(p['decisions'])==6 and all(d['status']=='pending_user_approval' and all(d[k] is None for k in ['approved_by','approved_at','approval_evidence']) for d in p['decisions']),'APP decisions auto-approved')
        need(len(p['risk_gates'])==14 and all(g['status']=='open' for g in p['risk_gates']),'Risk gate closed')
        need(p['SC04_replacement_approved'] is False and p['chosen_distribution_channels']==[],'Platform replacement selected')
        return dict(batch_final=36,prior_visual_not_reviewed=2,archive_acceptances_not_reviewed=2,APP_pending=6,risks_open=14)
    run('image_archive_and_platform_gates_kept_separate',gates)
    def sources():
        s=read('docs/reviews/M0-03A/evidence/source_register.json')['references'];count=0
        for k,spans in s.items():
            for a in spans:
                p=ROOT/a['path'];raw=p.read_bytes();t=p.read_text('utf-8');ls=t.splitlines()
                need(sha(raw)==a['file_sha256'] and sha(t.encode('utf-8'))==a['normalized_text_sha256'],'Source bytes/text changed: '+k)
                need(1<=a['start_line']<=a['end_line']<=len(ls),'Invalid source span')
                need(sha('\n'.join(ls[a['start_line']-1:a['end_line']]).encode('utf-8'))==a['excerpt_sha256'],'Source excerpt differs');count+=1
        return dict(reference_keys=len(s),spans=count)
    run('original_source_locator_and_excerpt_hashes',sources)
    def product_approval():
        raw=(ROOT/approval['proposal_path']).read_bytes();need(sha(raw)==approval['proposal_sha256'],'Sealed proposal hash differs')
        need((ROOT/'docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md').read_bytes().endswith(raw),'Original approved proposal text overwritten')
        need(approval['exact_reply']=='批准上述三项方案' and approval['approver']=='current_user' and approval['approval_source']=='explicit_current_user_reply_to_specific_three_item_question','Owner approval source absent')
        need(approval['original_message_timestamp'] is None and approval['original_message_permalink'] is None and approval['independent_github_approve_review'] is False,'Approval timestamp/URL/review fabricated')
        need([a['id'] for a in approval['approved_items']]==['UIC-P01','UIC-P02','UIC-P03'] and all(a['status']=='approved' for a in approval['approved_items']),'Three approved IDs differ')
        text=(ROOT/'DECISION_LOG.md').read_text('utf-8').split('# UI-REF-FINAL-20261017',1)[0]
        need(all(k in text for k in ['UIC-P01','UIC-P02','UIC-P03','校园日常','校园美食','学习生活','校园风景','今日心情','approved']),'New decision layer incomplete')
        need(task['product_approved_ids']==['UIC-P01','UIC-P02','UIC-P03'],'Task approval boundary differs')
        return dict(explicit_owner_approved=3,sealed_original_sha256=sha(raw),additional_visual_or_platform_approvals=False)
    run('explicit_three_product_approvals_and_original_proposal_hash',product_approval)
    def theme_index():
        need(set(theme['palettes'])=={'light','dark'} and all(len(v)==18 for v in theme['palettes'].values()),'Two 18-role palettes required')
        need(set(theme['palettes']['light'])==set(theme['palettes']['dark']),'Semantic roles differ')
        need(all(re.fullmatch(r'#[0-9A-F]{6}',c) for p in theme['palettes'].values() for c in p.values()),'Invalid candidate hex')
        need(len(theme['metrics'])==23 and len({m['id'] for m in theme['metrics']})==23,'Metric denominator differs')
        need(all(m['status']=='candidate_not_frozen' and isinstance(m['value'],(int,float)) and m['value']>=0 for m in theme['metrics']),'Metric falsely frozen/invalid')
        states={s['id']:s for s in bspec['states']};need(set(theme['state_tokens'])==set(states),'30 state coverage differs')
        for k,v in theme['state_tokens'].items():
            need(v['name']==states[k]['name'] and v['non_color_cue'],'State identity/cue missing')
            need(all(v[r] in p for p in theme['palettes'].values() for r in ['foreground','background']),'State token unknown')
        need(set(theme['component_ids'])=={c['id'] for c in bspec['components']},'16 component index differs')
        text=(ROOT/DESIGN).read_text('utf-8')
        need(set(re.findall(r'^\| (UIB-C\d{2}) \|',text,re.M))==set(theme['component_ids']),'Readable component index differs')
        need(set(re.findall(r'^\| (UIB-S\d{2}) ·',text,re.M))==set(states),'Readable state index differs')
        need(all(m['id'] in text for m in theme['metrics']),'Readable metric index missing')
        need(theme['status']=='reviewable_candidate_not_frozen' and not theme['product_approval'] and not theme['production_palette_selected'] and theme['visual_acceptance']=='not_reviewed','Candidate falsely approved')
        need(theme['scale_test_points_status']=='proposed_sampling_not_scaling_cap','Font scale cap silently added')
        return dict(themes=2,semantic_roles_each=18,metrics=23,components=16,states=30,production_visual_approval=False)
    run('visual_parameters_and_component_state_bidirectional_indices',theme_index)
    def maths():
        need(contrast['input_sha256']==sha((ROOT/EV/'visual_parameters.json').read_bytes()),'Math input hash differs')
        need(len(contrast['pairs'])==32 and len({(p['theme'],p['foreground'],p['background']) for p in contrast['pairs']})==32,'32 unique specified pairs required')
        for p in contrast['pairs']:
            palette=theme['palettes'][p['theme']];need(palette[p['foreground']]==p['foreground_hex'] and palette[p['background']]==p['background_hex'],'Pair hex mismatches token')
            hi,lo=sorted([lum(p['foreground_hex']),lum(p['background_hex'])],reverse=True);r=(hi+.05)/(lo+.05);threshold=4.5 if p['kind']=='text' else 3
            need(abs(r-p['ratio_unrounded'])<1e-12 and p['reference_threshold']==threshold and p['reference_met']==(r>=threshold),'Math/threshold classification differs')
            need(p['reference_met'],'Specified candidate combination below stated threshold')
        prior=read('docs/reviews/M0-03B/evidence/contrast_results.json');bad=[p for p in prior['pairs'] if not p['text_4_5_reference_met']]
        need(len(bad)==len(contrast['historical_diagnostics'])==3,'Historical low-contrast diagnostics lost')
        for p,q in zip(bad,contrast['historical_diagnostics']):need(p['ratio_unrounded']==q['ratio_unrounded'] and q['ordinary_text_reference_met'] is False,'Historical diagnostic falsified')
        return dict(specified_candidate_pairs=32,math_reference_met=32,historical_below_threshold_examples_retained=3,actual_screenshot_or_device_validation=False)
    run('candidate_contrast_math_and_honest_old_diagnostics',maths)
    def asset_inventory():
        refs=assets['references'];expected=batch['assets']+prior['assets'];need(len(refs)==38 and len({r['path'] for r in refs})==38,'Asset reference index differs')
        for r,a in zip(refs,expected):
            need(r['path']==a['repository_path'] and r['sha256']==sha((ROOT/r['path']).read_bytes()) and r['license_status']==a['license_status'] and r['license_evidence'] is None,'Asset identity/license changed')
        missing=[];count=0
        for directory in assets['named_local_source_roots']:
            root=Path(directory['root'])
            if not root.is_dir():missing.append(str(root));continue
            got={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
            need(got=={p['relative_path'] for p in directory['files']},'Named source directory inventory changed')
            for f in directory['files']:
                p=root/f['relative_path'];need(sha(p.read_bytes())==f['sha256'] and p.stat().st_mtime_ns==f['mtime_ns'],'Local original source bytes/mtime changed');count+=1
                matches=[r['id'] for r in refs if r['sha256']==f['sha256']]
                need(f['exact_reference_match']==(matches[0] if matches else None),'Local reference match index differs')
        for w in assets['word_container_scan']:
            p=ROOT/w['path'];need(sha(p.read_bytes())==w['sha256'],'Word source changed')
            with zipfile.ZipFile(p) as z:need(sum(n.startswith('word/media/') and not n.endswith('/') for n in z.namelist())==w['embedded_media']==0 and sum(n.startswith('word/fonts/') and not n.endswith('/') for n in z.namelist())==w['embedded_fonts']==0,'Word media/font count differs')
        independent=[p for p in files if Path(p).suffix.lower() in {'.svg','.ttf','.otf','.woff','.woff2'}]
        licenses=[p for p in files if any(k in Path(p).name.upper() for k in ['LICENSE','LICENCE','COPYING','NOTICE'])]
        need(independent==assets['existing_independent_font_or_svg_files']==[] and licenses==assets['repository_license_notice_files']==[],'Independent asset/license inventory differs')
        need(assets['clearance_status']=='missing_source_and_license_evidence' and all(n['license'] is None and n['evidence'] is None for n in assets['independent_material_needs']),'License falsely cleared')
        return dict(status='not_run' if missing else 'passed',references=38,source_files_verified=count,missing_named_roots=missing,word_sources=5,independent_files=0,license_clearance=False)
    run('actual_asset_inventory_named_local_sources_and_license_gaps',asset_inventory)
    def phase_review():
        need(len(stage['gates'])==8 and stage['full_M0_03_status']=='not_completed_not_accepted' and stage['M0_04_status']=='not_started','Stage prematurely completed')
        gs={g['id']:g for g in stage['gates']};need(gs['UIC-G03']['status']=='approved_by_current_user' and gs['UIC-G06']['status']=='missing_source_and_license_evidence' and gs['UIC-G08']['status']=='not_accepted','Phase approval/license boundaries wrong')
        expected=dict(status='not_reviewed',reviewer=None,reviewed_at=None,evidence=None)
        need(task['human_acceptance']==expected and stage['phase_acceptance']==expected,'Human/phase acceptance fabricated')
        need(task['full_M0_03']=='not_completed' and task['M0_04']=='not_started' and task['implementation']=='not_started' and task['business_validation']=='not_run' and task['device_validation']=='not_run','Downstream work fabricated')
        need(task['authorization']['inherited_merge_instruction']=='你要是审查完觉得没问题就替我合并了','Conditional merge authority missing')
        need(review['status']=='passed_for_document_scope' and review['review_type']=='assistant_document_review_under_owner_delegation' and review['independent_human_review'] is False and review['human_approval_evidence'] is None and not review['blocking_findings'],'Delegated document review incomplete')
        for p,h in review['reviewed_file_sha256'].items():need(sha((ROOT/p).read_bytes())==h,'Reviewed file changed: '+p)
        return dict(stage_gates=8,approved_products=3,full_phase_accepted=False,assistant_document_review=True,independent_human_review=False)
    run('phase_exit_real_approval_and_delegated_review_boundaries',phase_review)
    def branch():
        name=git('branch','--show-current').decode().strip();need(name=='docs/m0-03c-ui-closure' or args.allow_merge_checkout,'Unexpected checkout')
        need(git('merge-base','HEAD',BASE).decode().strip()==BASE,'Baseline not ancestor')
        return dict(baseline_main=BASE,observed_head=git('rev-parse','HEAD').decode().strip(),branch=name,post_merge=args.allow_merge_checkout)
    run('isolated_branch_and_observed_head',branch)
    passed=sum(c['status']=='passed' for c in checks)
    result=dict(task_id='M0-03C',started_at_utc=started,finished_at_utc=datetime.now(timezone.utc).isoformat(),baseline_main=BASE,
        observed_head=git('rev-parse','HEAD').decode().strip(),invocation=sys.argv,status='passed' if passed==len(checks) else 'failed' if any(c['status']=='failed' for c in checks) else 'incomplete',checks_passed=passed,check_count=len(checks),checks=checks,
        prior_completed_commands=json.loads(args.command_log.read_text('utf-8')) if args.command_log else [],
        limitations=['Structural/hash/math checks do not prove rendered accessibility, security, implementation or licensing.',
            'Exactly three product rules were explicitly approved by the owner; this does not approve visual candidates, platform choices or full M0-03 acceptance.',
            'Historical task scripts embed earlier branch/scope; applicable original pure functions reused without modifying old evidence.',
            'GitHub merge, CI and final remote refs are verified separately.'])
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(dict(status=result['status'],checks_passed=passed,check_count=len(checks),failed=[c for c in checks if c['status']=='failed'],output=str(out)),ensure_ascii=False))
    return 0 if result['status']=='passed' else 1
if __name__=='__main__':raise SystemExit(main())
