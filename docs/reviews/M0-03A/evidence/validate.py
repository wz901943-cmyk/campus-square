#!/usr/bin/env python3
"""Read-only M0-03A document/image checks. Writes only explicit --output.

This validates trace structure and preserved bytes, not semantic entailment,
product acceptance, author identity, runtime behavior or business correctness.
Original M0 checkers are reused without changing their historical results.
"""
from pathlib import Path
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
import re
import subprocess
import sys
import zipfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
EV = Path('docs/reviews/M0-03A/evidence')
BASE = '32b39f9b0837d94fa3ffa52e919c920276cadc5e'
ALLOWED = {'AGENTS.md', 'PROJECT_PROGRESS.md', 'HANDOFF.md', 'CHANGELOG.md', 'CHATGPT_KNOWLEDGE_PACK.md'}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, check=True).stdout


def read(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'))


def require(condition, rule):
    if not condition:
        raise ValueError(rule)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--source-zip', type=Path, default=ROOT.parent/'picture.zip')
    parser.add_argument('--command-log', type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    # An output inside this task is deliberate; no historical files allowed.
    if output.is_relative_to(ROOT):
        require(output == (ROOT/EV/'validation_results.json').resolve(), 'Only this task validation report may be written within repository')
    started = datetime.now(timezone.utc).isoformat()
    spec = importlib.util.spec_from_file_location('original_m0_checks', ROOT/'scripts/check_m0_01.py')
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    base_tree = old.git_tree(ROOT, BASE)
    paths = sorted(set(p.decode('utf-8') for p in git('ls-files', '--cached', '--others', '--exclude-standard', '-z').split(b'\0') if p))
    paths = [p for p in paths if (ROOT/p).is_file()]
    trace = read(EV/'ui_trace_matrix.json')
    task = read(EV/'task_record.json')
    findings = read(EV/'findings.json')['findings']
    states = read(EV/'state_coverage.json')['states']
    sources = read(EV/'source_register.json')['references']
    batch = read('docs/design/references/UI_REFERENCE_MANIFEST.json')
    prior = read('docs/design/references/sources.json')
    checks = []

    def run(name, fn):
        try:
            result = fn() or {}
            status = result.pop('status', 'passed')
            if 'passed' in result:
                status = 'passed' if result.pop('passed') else 'failed'
            checks.append(dict(name=name, status=status, **result))
        except Exception as exc:
            checks.append(dict(name=name, status='failed', error_type=type(exc).__name__, error=str(exc)))

    def preserved():
        changed = []
        for p, a in base_tree.items():
            require((ROOT/p).is_file(), 'Baseline file missing: '+p)
            if (ROOT/p).read_bytes() != a['raw']:
                changed.append(p)
        require(set(changed) == ALLOWED, 'Unexpected baseline modifications: '+str(changed))
        for p in ALLOWED - {'CHATGPT_KNOWLEDGE_PACK.md'}:
            require((ROOT/p).read_bytes().endswith(base_tree[p]['raw']), 'Historical body no longer byte-identical: '+p)
        new = sorted(set(paths)-set(base_tree))
        require(all(p.startswith('docs/reviews/M0-03A/') for p in new), 'New file outside authorized review folder')
        require(all(Path(p).suffix in {'.md', '.json', '.py'} for p in new), 'Unexpected new binary or implementation asset')
        require([p for p in new if p.endswith('.py')] == ['docs/reviews/M0-03A/evidence/validate.py'], 'Unexpected executable file')
        return dict(baseline_file_count=len(base_tree), unchanged_baseline_files=len(base_tree)-len(changed), changed_baseline_files=sorted(changed), new_files=new,
                    historical_bodies_preserved=4, original_scripts_unchanged=True)
    run('baseline_scope_and_historical_byte_preservation', preserved)

    def json_syntax():
        files=[p for p in paths if p.endswith('.json')]
        for p in files:
            read(p)
        return dict(json_files=len(files))
    run('repository_json_syntax', json_syntax)
    run('original_18_source_pack_index_body_hash', lambda: old.check_knowledge_pack(ROOT))
    run('original_local_markdown_links', lambda: old.check_markdown_links(ROOT, paths))
    changed_paths=[p for p in paths if p not in base_tree or (ROOT/p).read_bytes()!=base_tree[p]['raw']]
    run('original_sensitive_pattern_scan_changed_files', lambda: old.check_sensitive_files(ROOT, changed_paths))

    def images():
        from PIL import Image
        all_assets=batch['assets']+prior['assets']
        require(len(batch['assets'])==36 and len(prior['assets'])==2, 'Archive image denominator differs')
        require(len({a['repository_path'] for a in all_assets})==38, 'Duplicate image path')
        formats=Counter()
        for a in all_assets:
            path=ROOT/a['repository_path']; raw=path.read_bytes()
            require(sha(raw)==a['sha256'], 'Original image hash differs: '+a['repository_path'])
            require(len(raw)==a['size_bytes'], 'Original image size differs')
            with Image.open(io.BytesIO(raw)) as im:
                require(im.format==a['format'] and im.size==(a['width_px'],a['height_px']), 'Image metadata differs')
                im.verify()
            with Image.open(io.BytesIO(raw)) as im:
                im.load()
                require(getattr(im, 'n_frames', 1)==1, 'Unexpected image animation')
            require(raw==base_tree[a['repository_path']]['raw'], 'Image differs from main baseline')
            formats[a['format']]+=1
        directory=ROOT/'docs/design/references'
        actual={p.relative_to(ROOT).as_posix() for p in directory.rglob('*') if p.is_file() and p.suffix.lower() in {'.png','.jpg','.jpeg'}}
        require(actual=={a['repository_path'] for a in all_assets}, 'Unindexed/extra image')
        return dict(original_images=38, batch_images=36, prior_images=2, hashes_equal=38, metadata_equal=38, full_decodes=38, formats=dict(formats))
    run('all_38_original_image_hash_metadata_and_full_decode', images)

    def source_zip():
        if not args.source_zip.is_file():
            return dict(status='not_run', reason='Original ZIP unavailable; use --source-zip to supply original. No source identity claimed.')
        raw=args.source_zip.read_bytes()
        require(sha(raw)==batch['input_zip']['zip_sha256'], 'Original ZIP hash differs')
        require(len(raw)==batch['input_zip']['zip_size_bytes'], 'Original ZIP byte count differs')
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            require(z.testzip() is None, 'Original ZIP CRC failure')
            infos=z.infolist()
            require(len(infos)==batch['input_zip']['entry_count'], 'ZIP entry count differs')
            require(sum(not a.is_dir() for a in infos)==36, 'ZIP file count differs')
            for a in batch['assets']:
                require(z.read(a['zip_path'])==(ROOT/a['repository_path']).read_bytes(), 'ZIP/image bytes differ: '+a['id'])
        return dict(zip_sha256=sha(raw), entries=len(infos), crc_all_passed=True, byte_identical_originals=36)
    run('original_zip_crc_hash_and_36_byte_identities', source_zip)

    def confirmations():
        require(all(a['confirmation_status']=='user_confirmed_final' for a in batch['assets']), 'Batch final confirmation differs')
        require(all(a['detailed_visual_acceptance_status']=='not_reviewed' for a in prior['assets']), 'Prior image visual acceptance altered')
        require(prior['archive_delivery_human_acceptance_status']=='not_reviewed', 'Prior archive human acceptance altered')
        require(all(prior[k] is None for k in ('accepted_by','accepted_at','acceptance_evidence')), 'Prior archive reviewer fabricated')
        acceptance=batch['archive_delivery']
        require(acceptance['human_acceptance_status']=='not_reviewed', 'Batch archive self-approved')
        require(all(acceptance[k] is None for k in ('reviewer','accepted_at','acceptance_evidence')), 'Batch archive reviewer fabricated')
        return dict(batch_final=36, prior_visual_not_reviewed=2, archive_acceptances_not_reviewed=2)
    run('independent_confirmation_and_archive_acceptance_states', confirmations)

    def source_locs():
        count=0
        for key, spans in sources.items():
            require(bool(spans), 'Empty source key: '+key)
            for s in spans:
                path=ROOT/s['path']; raw=path.read_bytes(); text=path.read_text(encoding='utf-8'); lines=text.splitlines()
                require(sha(raw)==s['file_sha256'], 'Source file hash differs: '+key)
                require(sha(text.encode('utf-8'))==s['normalized_text_sha256'], 'Normalized source hash differs: '+key)
                require(1<=s['start_line']<=s['end_line']<=len(lines), 'Source line span invalid: '+key)
                excerpt='\n'.join(lines[s['start_line']-1:s['end_line']])
                require(sha(excerpt.encode('utf-8'))==s['excerpt_sha256'], 'Source excerpt hash differs: '+key)
                if re.fullmatch('D\\d{3}',key):
                    require(key in excerpt, 'Source D identity missing: '+key)
                if key.startswith('REQ-'):
                    require(key in excerpt, 'Source REQ identity missing: '+key)
                count+=1
        return dict(reference_keys=len(sources), source_spans=count, original_decisions=100, existing_child_ids=35)
    run('source_file_normalized_text_excerpt_hash_and_lines', source_locs)

    def crossrefs():
        ims=trace['images']; ids={x['id'] for x in ims}; fs={f['id'] for f in findings}
        expected={a['id'] for a in batch['assets']}|{'ARCHIVE-HOME-V2','ARCHIVE-THREE-PANEL-V1'}
        require(ids==expected and len(ims)==38, 'Image matrix ID denominator differs')
        require(len(findings)==len(fs)==13 and len(states)==len({s['id'] for s in states})==19, 'Finding/state ID count differs')
        for x in ims:
            require(sha((ROOT/x['path']).read_bytes())==x['sha256'], 'Trace original hash differs')
            require(all(v in sources for v in x['refs']), 'Trace source key invalid: '+x['id'])
            require(set(x['findings']) <= fs, 'Trace finding missing')
            require(x['observation'] and x['evidence_limits'] and x['evidence_level']=='static_reference_only', 'Observation lacks limits')
            require(x['establishes_implementation'] is False and x['establishes_human_acceptance'] is False, 'Static reference incorrectly establishes acceptance')
        for x in findings+states:
            require(set(x['images'])<=ids and set(x['refs'])<=set(sources), 'Cross reference invalid: '+x['id'])
        for f in findings:
            expected_images={x['id'] for x in ims if f['id'] in x['findings']}
            require(set(f['images'])==expected_images, 'Finding/image reverse index differs: '+f['id'])
        require({x['id'] for x in trace['ui_decision_reverse_coverage']}=={f'D{i:03d}' for i in range(29,43)}, 'UI reverse D coverage differs')
        req=trace['approved_subrequirement_reverse_coverage']
        require(len(req)==35 and {x['id'] for x in req}=={k for k in sources if k.startswith('REQ-')}, 'Known 35 REQ denominator differs')
        for x in trace['ui_decision_reverse_coverage']+req:
            require(set(x['images'])<=ids and x['assessment'], 'Reverse coverage invalid: '+x['id'])
        req_lines=(ROOT/'docs/reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md').read_text('utf-8').splitlines()
        for x in req:
            s=sources[x['id']][0]; cols=[v.strip() for v in req_lines[s['start_line']-1].strip('|').split('|')]
            require((x['title'],x['priority'],x['scope_nature'],x['stage'])==tuple(cols[1:5]), 'Existing REQ priority/scope/stage rewritten')
            require(set(x['images'])=={im['id'] for im in ims if x['id'] in im['refs']}, 'REQ image forward/reverse index differs: '+x['id'])
        markdown=(ROOT/'docs/reviews/M0-03A/REFERENCE_REQUIREMENT_MATRIX.md').read_text('utf-8')
        indexed=re.findall(r'^\| \[((?:UI-REF-\d{3})|(?:ARCHIVE-[A-Z0-9-]+))\]\(', markdown, re.M)
        require(len(indexed)==38 and set(indexed)==ids, 'Human-readable 38-image index differs')
        return dict(images=38, ui_decisions=14, existing_subrequirements=35, findings=13, state_groups=19,
                    semantic_or_functional_entailment_verified=False)
    run('bidirectional_image_finding_state_source_references', crossrefs)

    def human_states():
        h=task['human_acceptance']
        require(h==dict(status='not_reviewed',reviewer=None,reviewed_at=None,evidence=None), 'Task human acceptance fabricated')
        require(task['baseline_main']==BASE and task['authorization']['status']=='authorized_limited_subtask', 'Task base/authority differs')
        require(task['pr_required_state']=='open_draft_unmerged', 'Draft gate absent')
        require(task['implementation_status']=='not_started' and task['business_validation']=='not_run' and task['device_validation']=='not_run' and task['deployment']=='not_run', 'Downstream status fabricated')
        require(all(f['status']=='open' and f['human_acceptance_status']=='not_reviewed' and all(f[k] is None for k in ('reviewer','reviewed_at','review_evidence')) for f in findings), 'Finding self-approved')
        require(sum(f['owner_question'] is True for f in findings)==4, 'Owner question count differs')
        require(all(s['functional_validation']=='not_run' for s in states), 'Static states marked functionally passed')
        return dict(owner_questions=4, findings_open=13, task_human_acceptance='not_reviewed', implementation='not_started', business_tests='not_run')
    run('task_authorization_and_independent_human_gates', human_states)

    def app_gates():
        p=read('docs/reviews/CR-APP-001/evidence/reconcile/pending_decisions.json')
        require(len(p['decisions'])==6 and all(d['status']=='pending_user_approval' for d in p['decisions']), 'APP pending decisions changed')
        require(all(d[k] is None for d in p['decisions'] for k in ('approved_by','approved_at','approval_evidence')), 'APP decision approval fabricated')
        require(len(p['risk_gates'])==14 and all(g['status']=='open' for g in p['risk_gates']), 'Risk gate closed')
        require(p['SC04_replacement_approved'] is False and p['chosen_distribution_channels']==[], 'Platform choice approved')
        return dict(pending_app_decisions=6, open_risks=14, sc04_replacement_approved=False, distribution_channels=[])
    run('six_pending_platform_decisions_and_14_open_gates', app_gates)

    def head_gate():
        branch=git('branch','--show-current').decode().strip()
        require(branch=='docs/m0-03a-ui-crosscheck', 'Wrong branch')
        require(git('merge-base', 'HEAD', BASE).decode().strip()==BASE, 'Main baseline is not ancestor')
        return dict(branch=branch, baseline_main=BASE, observed_head=git('rev-parse','HEAD').decode().strip(),
                    remote_main_not_checked_by_this_offline_driver=True)
    run('isolated_branch_and_baseline_ancestry', head_gate)

    passed=sum(c['status']=='passed' for c in checks)
    report=dict(task_id='M0-03A',started_at_utc=started,finished_at_utc=datetime.now(timezone.utc).isoformat(),
        invocation=sys.argv, baseline_main=BASE, observed_head=git('rev-parse','HEAD').decode().strip(),
        status='passed' if passed==len(checks) else 'incomplete' if not any(c['status']=='failed' for c in checks) else 'failed',
        checks_passed=passed,check_count=len(checks),checks=checks,
        prior_completed_commands=json.loads(args.command_log.read_text('utf-8')) if args.command_log else [],
        human_acceptance_status='not_reviewed',
        limitations=['Static AI observations are not independent human review.',
            'Reference/hash/link checks do not prove semantic correctness, business implementation, security or device performance.',
            'GitHub Draft/merge state and final remote HEAD are verified separately at delivery.',
            'Historical M0 full scripts are not rerun wholesale because they embed old task scope/baselines and would overwrite or misstate unrelated acceptance. Applicable pure checks are reused unchanged.'])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(dict(status=report['status'],checks_passed=passed,check_count=len(checks),
        output=str(output),failed=[c for c in checks if c['status']=='failed']),ensure_ascii=False))
    return 0 if report['status']=='passed' else 1


if __name__=='__main__':
    raise SystemExit(main())
