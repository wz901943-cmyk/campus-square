#!/usr/bin/env python3
"""Read-only M0-03B documentation checks; only --output is written.

Uses unchanged historical pure check functions. Never approves product policy,
human acceptance, runtime accessibility/security, or a GitHub merge.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import argparse, hashlib, importlib.util, io, json, re, subprocess, sys, zipfile
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
EV=Path('docs/reviews/M0-03B/evidence')
BASE='41a9c6fec5ac2f050f4a5779e4da5557c0ccc05c'
ALLOWED={'AGENTS.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
DESIGN={f'docs/design/M0_03B_{s}_SPEC.md' for s in ['PAGE_AND_COMPONENT','FORM_FIELD','STATE_AND_ROLE','THEME_ACCESSIBILITY']}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def git(*a):return subprocess.check_output(['git',*a],cwd=ROOT)
def read(p):return json.loads((ROOT/p).read_text('utf-8'))
def need(ok,rule):
    if not ok:raise ValueError(rule)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--source-zip',type=Path,default=ROOT.parent/'picture.zip')
    parser.add_argument('--command-log',type=Path)
    parser.add_argument('--allow-merge-checkout',action='store_true',help='Read-only verification after authorized merge; does not execute a merge.')
    args=parser.parse_args();out=args.output.resolve()
    if out.is_relative_to(ROOT):need(out==(ROOT/EV/'validation_results.json').resolve(),'Refusing to write historical files')
    started=datetime.now(timezone.utc).isoformat()
    specmod=importlib.util.spec_from_file_location('old',ROOT/'scripts/check_m0_01.py')
    old=importlib.util.module_from_spec(specmod);specmod.loader.exec_module(old)
    base=old.git_tree(ROOT,BASE)
    files=sorted(set(p.decode('utf-8') for p in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if p))
    files=[p for p in files if (ROOT/p).is_file()]
    spec=read(EV/'spec_register.json');task=read(EV/'task_record.json');review=read(EV/'review_record.json')
    batch=read('docs/design/references/UI_REFERENCE_MANIFEST.json');prior=read('docs/design/references/sources.json')
    original_trace=read('docs/reviews/M0-03A/evidence/ui_trace_matrix.json')
    sources=read('docs/reviews/M0-03A/evidence/source_register.json')['references']
    checks=[]
    def run(name,fn):
        try:
            data=fn() or {};status=data.pop('status','passed')
            if 'passed' in data:status='passed' if data.pop('passed') else 'failed'
            checks.append(dict(name=name,status=status,**data))
        except Exception as e:checks.append(dict(name=name,status='failed',error_type=type(e).__name__,error=str(e)))
    def scope():
        changed=[]
        for p,v in base.items():
            need((ROOT/p).is_file(),'Baseline file missing: '+p)
            if (ROOT/p).read_bytes()!=v['raw']:changed.append(p)
        need(set(changed)==ALLOWED,'Unexpected baseline edits: '+str(changed))
        for p in ALLOWED-{'CHATGPT_KNOWLEDGE_PACK.md'}:need((ROOT/p).read_bytes().endswith(base[p]['raw']),'Historical body changed: '+p)
        new=sorted(set(files)-set(base))
        need(set(p for p in new if p.startswith('docs/design/'))==DESIGN,'Design document set differs')
        need(all(p in DESIGN or p.startswith('docs/reviews/M0-03B/') for p in new),'New file outside scope')
        need([p for p in new if p.endswith('.py')]==['docs/reviews/M0-03B/evidence/validate.py'],'Unexpected executable')
        need(all(Path(p).suffix in {'.md','.json','.py'} for p in new),'Unexpected binary')
        return dict(baseline_files=len(base),unchanged_baseline_files=len(base)-len(changed),modified_baseline_files=sorted(changed),new_files=new,historical_bodies_preserved=4)
    run('scope_and_all_historical_original_bytes',scope)
    def syntax():
        js=[p for p in files if p.endswith('.json')]
        for p in js:read(p)
        return dict(json_files=len(js))
    run('all_repository_json_syntax',syntax)
    run('original_18_source_pack_body_index_hash',lambda:old.check_knowledge_pack(ROOT))
    run('original_markdown_local_targets_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[p for p in files if p not in base or (ROOT/p).read_bytes()!=base[p]['raw']]
    run('original_sensitive_pattern_scan_changed_files',lambda:old.check_sensitive_files(ROOT,changed))
    def imgs():
        from PIL import Image
        assets=batch['assets']+prior['assets'];formats=Counter()
        need(len(batch['assets'])==36 and len(prior['assets'])==2,'Image denominator differs')
        for a in assets:
            raw=(ROOT/a['repository_path']).read_bytes()
            need(sha(raw)==a['sha256'] and len(raw)==a['size_bytes'],'Image hash/size differs')
            need(raw==base[a['repository_path']]['raw'],'Image changed from baseline')
            with Image.open(io.BytesIO(raw)) as im:
                need(im.format==a['format'] and im.size==(a['width_px'],a['height_px']),'Image metadata differs');im.verify()
            with Image.open(io.BytesIO(raw)) as im:im.load();need(getattr(im,'n_frames',1)==1,'Unexpected animated image')
            formats[a['format']]+=1
        actual={p.relative_to(ROOT).as_posix() for p in (ROOT/'docs/design/references').rglob('*') if p.suffix.lower() in {'.png','.jpg','.jpeg'}}
        need(actual=={a['repository_path'] for a in assets},'Unindexed original')
        return dict(original_images=38,hash_equal=38,full_decode=38,formats=dict(formats))
    run('all_38_image_hash_metadata_and_full_decode',imgs)
    def zipcheck():
        if not args.source_zip.is_file():return dict(status='not_run',reason='Original source ZIP not available')
        raw=args.source_zip.read_bytes();need(sha(raw)==batch['input_zip']['zip_sha256'],'Source ZIP hash differs')
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            need(z.testzip() is None,'ZIP CRC differs')
            need(len(z.infolist())==37 and sum(not a.is_dir() for a in z.infolist())==36,'ZIP denominator differs')
            for a in batch['assets']:need(z.read(a['zip_path'])==(ROOT/a['repository_path']).read_bytes(),'ZIP original mismatch: '+a['id'])
        return dict(entries=37,crc_all_passed=True,byte_identical_originals=36,zip_sha256=sha(raw))
    run('source_zip_crc_and_36_byte_identities',zipcheck)
    def confirmations():
        need(all(a['confirmation_status']=='user_confirmed_final' for a in batch['assets']),'Final confirmation changed')
        need(all(a['detailed_visual_acceptance_status']=='not_reviewed' for a in prior['assets']),'Prior detailed acceptance changed')
        need(prior['archive_delivery_human_acceptance_status']=='not_reviewed' and all(prior[k] is None for k in ['accepted_by','accepted_at','acceptance_evidence']),'Prior archive acceptance fabricated')
        a=batch['archive_delivery'];need(a['human_acceptance_status']=='not_reviewed' and all(a[k] is None for k in ['reviewer','accepted_at','acceptance_evidence']),'Batch archive acceptance fabricated')
        return dict(batch_final_confirmed=36,prior_detailed_not_reviewed=2,archive_acceptances_not_reviewed=2)
    run('image_confirmation_and_archive_acceptance_separation',confirmations)
    def source_spans():
        count=0
        for k,ss in sources.items():
            for s in ss:
                p=ROOT/s['path'];text=p.read_text('utf-8');ls=text.splitlines()
                need(sha(p.read_bytes())==s['file_sha256'],'Source bytes changed: '+k)
                need(sha(text.encode('utf-8'))==s['normalized_text_sha256'],'Normalized source differs')
                need(1<=s['start_line']<=s['end_line']<=len(ls),'Source span invalid')
                need(sha('\n'.join(ls[s['start_line']-1:s['end_line']]).encode('utf-8'))==s['excerpt_sha256'],'Source excerpt differs');count+=1
        return dict(source_keys=len(sources),source_spans=count,product_source_files_unchanged=True)
    run('existing_source_locators_and_file_excerpt_hashes',source_spans)
    def traces():
        groups={k:{v['id']:v for v in spec[k]} for k in ['pages','forms','components','actions','states','roles']}
        expected=dict(pages=35,forms=11,components=16,actions=17,states=30,roles=8)
        for k,v in expected.items():need(len(groups[k])==len(spec[k])==v,'Duplicate/missing IDs: '+k)
        for k in ['pages','forms','components','actions','roles']:
            for obj in spec[k]:need(set(obj['refs'])<=set(sources),'Unknown source key in '+obj['id'])
        ids={im['id'] for im in original_trace['images']};families={s['id'] for s in read('docs/reviews/M0-03A/evidence/state_coverage.json')['states']}
        need(set(spec['image_to_pages'])==ids and len(ids)==38,'38 image reverse index differs')
        need(set(spec['audit_family_to_pages'])==families and len(families)==19,'19 family reverse index differs')
        for p in spec['pages']:
            need(set(p['actions'])<=set(groups['actions']) and set(p['components'])<=set(groups['components']),'Page actions/components missing')
            need(set(p['common_states'])<=set(groups['states']) and set(p['images'])<=ids and set(p['audit_families'])<=families,'Page state/image/family missing')
            need(p['form'] is None or p['form'] in groups['forms'],'Unknown form')
            need(p['entry'] and p['roles'] and p['content'] and p['edge_cases'],'Page behavior incomplete')
            need(p['runtime_validation']=='not_run','Runtime result fabricated')
        for im,ps in spec['image_to_pages'].items():need(bool(ps) and set(ps)=={p['id'] for p in spec['pages'] if im in p['images']},'Image/page reverse differs: '+im)
        for fam,ps in spec['audit_family_to_pages'].items():need(bool(ps) and set(ps)=={p['id'] for p in spec['pages'] if fam in p['audit_families']},'Family/page reverse differs: '+fam)
        for c in spec['components']:need(set(c['states'])<=set(groups['states']) and c['inputs'] and c['behavior'] and c['accessibility'],'Component contract incomplete')
        for a in spec['actions']:need(set(a['failure'].split())<=set(groups['states']) and a['guard'] and a['target'] and a['success'],'Action recovery incomplete')
        for s in spec['states']:need(all(s[k] for k in ['trigger','copy','controls','recovery','privacy']),'State recovery/privacy incomplete')
        categories=['校园跑腿','闲置交易','拼车出行','代购拼单','搭子组队','其他求助','校园生活']
        need(set(f['category'] for f in spec['forms'])==set(categories),'Seven categories changed')
        need({p['form'] for p in spec['pages'] if p['form']}==set(groups['forms']),'Form/page mapping incomplete')
        for f in spec['forms']:
            need(set(f['states'])<=set(groups['states']) and f['fields'] and set(f['images'])<=ids,'Form contract incomplete')
            need(f['title_rule_status']=='draft_proposal_not_product_approval','Title draft silently approved')
        # Check readable indices and references, not only the machine file.
        for group,file in [('pages','PAGE_AND_COMPONENT'),('forms','FORM_FIELD')]:
            text=(ROOT/f'docs/design/M0_03B_{file}_SPEC.md').read_text('utf-8')
            heading_ids=re.findall(r'^### (UIB-[PF]\d{2})｜',text,re.M)
            need(len(heading_ids)==len(groups[group]) and set(heading_ids)==set(groups[group]),'Readable document index differs: '+group)
        for file in DESIGN:
            text=(ROOT/file).read_text('utf-8')
            for ident in re.findall(r'UIB-([PCFASR])(\d{2})',text):
                kind,num=ident;key={'P':'pages','C':'components','F':'forms','A':'actions','S':'states','R':'roles'}[kind]
                need('UIB-'+kind+num in groups[key],'Invalid readable cross reference')
        return dict(**expected,images=38,audit_state_families=19,semantic_or_runtime_verification=False)
    run('page_form_component_action_state_and_image_bidirectional_indices',traces)
    def dispositions():
        old_find=read('docs/reviews/M0-03A/evidence/findings.json')['findings'];d=spec['finding_dispositions']
        need(len(d)==13 and {x['source_finding'] for x in d}=={x['id'] for x in old_find},'Finding denominator differs')
        need(all(x['status']=='open' for x in old_find),'Historical finding closed')
        for x in d:need(x['written'] and x['remaining'] and x['original_finding_status']=='open' and not x['product_approval_added'] and not x['risk_closed'],'Finding/policy silently approved')
        need(all(p['value'] is None and p['status']=='not_frozen' for p in spec['parameters']) and len(spec['parameters'])==10,'Parameter silently frozen')
        return dict(historical_findings_open=13,documentation_dispositions=13,parameters_unfrozen=10)
    run('finding_dispositions_and_unfrozen_parameter_boundaries',dispositions)
    def contrast():
        d=read(EV/'contrast_results.json')
        need(d['input_sha256']==sha((ROOT/'docs/design/UI_DESIGN_SYSTEM.md').read_bytes()),'Palette source differs')
        source=(ROOT/'docs/design/UI_DESIGN_SYSTEM.md').read_text('utf-8')
        def lum(c):
            vals=[int(c[i:i+2],16)/255 for i in (1,3,5)]
            vals=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]
            return sum(w*v for w,v in zip([.2126,.7152,.0722],vals))
        needs_attention=0
        for p in d['pairs']:
            for role in ['foreground','background']:
                if not p[role].startswith('#'):need(p[role+'_hex'] in source,'Candidate hex not in original palette')
            hi,lo=sorted([lum(p['foreground_hex']),lum(p['background_hex'])],reverse=True);v=(hi+.05)/(lo+.05)
            need(abs(v-p['ratio_unrounded'])<1e-12,'Contrast computation differs')
            need(p['text_4_5_reference_met']==(v>=4.5) and p['large_text_3_reference_met']==(v>=3) and p['nontext_3_reference_met']==(v>=3),'Rounded contrast threshold misclassified')
            needs_attention+=v<4.5
        need(d['dark_palette'] is None and d['dark_palette_status']=='not_selected','Dark palette falsely approved')
        return dict(candidate_pairs=len(d['pairs']),ordinary_text_reference_not_met=needs_attention,
                    computation_passed=True,production_accessibility_passed=False,diagnostic_failures_preserved=True)
    run('candidate_color_math_and_honest_threshold_results',contrast)
    def approvals():
        p=read('docs/reviews/CR-APP-001/evidence/reconcile/pending_decisions.json')
        need(len(p['decisions'])==6 and all(x['status']=='pending_user_approval' and all(x[k] is None for k in ['approved_by','approved_at','approval_evidence']) for x in p['decisions']),'APP approval changed')
        need(len(p['risk_gates'])==14 and all(x['status']=='open' for x in p['risk_gates']),'Risk gate closed')
        need(p['SC04_replacement_approved'] is False and p['chosen_distribution_channels']==[],'Platform replacement chosen')
        need(task['human_acceptance']==dict(status='not_reviewed',reviewer=None,reviewed_at=None,evidence=None),'Human acceptance fabricated')
        need(task['merge_authorization']=='approved_by_current_user_conditional_on_satisfactory_review_and_checks','User merge authorization missing')
        need(task['full_M0_03']=='not_completed' and task['M0_04']=='not_started' and task['implementation']=='not_started','Stage boundary advanced')
        need(not task['product_approvals_added'] and task['business_validation']=='not_run' and task['device_validation']=='not_run','Runtime validation fabricated')
        need(review['review_type']=='assistant_document_self_review_under_owner_delegation' and review['independent_human_review'] is False and review['human_approval_evidence'] is None,'Independent review fabricated')
        need(review['review_status']=='passed_for_document_scope' and review['reviewed_at_utc'] and not review['blocking_findings'],'Assistant review incomplete/blocked')
        for f,digest in review['reviewed_file_sha256'].items():need(sha((ROOT/f).read_bytes())==digest,'Reviewed document changed after review: '+f)
        return dict(app_pending=6,risks_open=14,assistant_document_review=review['review_status'],independent_human_review=False,conditional_merge_authorized=True)
    run('delegated_review_merge_authorization_and_product_gates',approvals)
    def branch():
        head=git('rev-parse','HEAD').decode().strip();name=git('branch','--show-current').decode().strip()
        need(git('merge-base','HEAD',BASE).decode().strip()==BASE,'Baseline not ancestor')
        need(name=='docs/m0-03b-ui-state-spec' or args.allow_merge_checkout,'Wrong checkout for pre-merge validation')
        return dict(baseline_main=BASE,observed_head=head,branch=name,post_merge_mode=args.allow_merge_checkout,
                    github_state_not_verified_by_offline_checker=True)
    run('isolated_branch_baseline_and_observed_head',branch)
    passed=sum(c['status']=='passed' for c in checks)
    report=dict(task_id='M0-03B',started_at_utc=started,finished_at_utc=datetime.now(timezone.utc).isoformat(),
        baseline_main=BASE,observed_head=git('rev-parse','HEAD').decode().strip(),invocation=sys.argv,
        status='passed' if passed==len(checks) else 'failed' if any(c['status']=='failed' for c in checks) else 'incomplete',
        checks_passed=passed,check_count=len(checks),checks=checks,
        prior_completed_commands=json.loads(args.command_log.read_text('utf-8')) if args.command_log else [],
        limitations=['Document/hash/link checks do not prove business correctness, security, actual UI behavior or accessibility conformance.',
            'Assistant document review is owner-delegated self-review, not independent human approval.',
            'Candidate contrast calculation preserves below-threshold examples; production combinations and dark values remain unselected.',
            'Prior task CLI embeds old scope/branch/HEAD. Applicable pure checks reused without rewriting historical evidence.',
            'GitHub merge/CI status and final remote refs are checked separately.'])
    out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(dict(status=report['status'],checks_passed=passed,check_count=len(checks),failed=[c for c in checks if c['status']=='failed'],output=str(out)),ensure_ascii=False))
    return 0 if report['status']=='passed' else 1
if __name__=='__main__':raise SystemExit(main())
