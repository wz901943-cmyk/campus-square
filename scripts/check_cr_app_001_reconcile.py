#!/usr/bin/env python3
"""Additional CR-APP-001 reconciliation evidence checks; no product approvals."""
from collections import Counter
from copy import deepcopy
from functools import lru_cache
from pathlib import Path
import ast
import hashlib
import json
import re
from unittest.mock import patch
from urllib.parse import urlsplit

import check_m0_01 as old
import check_m0_02 as m0

MAIN = '428dd210df0db06ce7f272b3194b8dfb66925d88'
START = '09f32148f396d763fb0762848127c94164709c23'
BASE = '9d58836f5fc08e9040b6cb9fa86cccec72de55bc'
DIR = Path('docs/reviews/CR-APP-001')
E = DIR / 'evidence/reconcile'
ACTIVE = {'AGENTS.md', 'PROJECT_CONTEXT.md', 'DECISION_LOG.md', 'PROJECT_PROGRESS.md',
          'HANDOFF.md', 'CHANGELOG.md', 'README.md', 'SYNC_POLICY.md', 'CHATGPT_KNOWLEDGE_PACK.md'}
SC = [f'SC-{i:02d}' for i in range(1, 7)]
APP = [f'APP-DEC-{i:02d}' for i in range(1, 7)]


def read(root, path):
    return json.loads((root / path).read_text(encoding='utf-8'))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def need(value, error, errors):
    if not value:
        errors.append(error)


def result(errors, **facts):
    return {'passed': not errors, 'errors': errors, **facts}


@lru_cache(maxsize=6)
def tree(root, ref):
    return old.git_tree(root, ref)


def merge_lineage(root):
    errors = []
    head = old.git(root, 'rev-parse', 'HEAD').stdout.decode().strip()
    pending = old.git(root, 'rev-parse', '--verify', 'MERGE_HEAD', check=False)
    if pending.returncode == 0:
        parents = [head, pending.stdout.decode().strip()]
        need(parents == [START, MAIN], 'unexpected pending merge parents', errors)
        state = 'ordinary_git_merge_in_progress'
    else:
        parents = old.git(root, 'show', '-s', '--format=%P', 'HEAD').stdout.decode().split()
        need(parents == [START, MAIN], 'final integration must retain ordered two parents', errors)
        for ref in (START, MAIN):
            need(old.git(root, 'merge-base', '--is-ancestor', ref, 'HEAD', check=False).returncode == 0,
                 'integration ancestor missing: ' + ref, errors)
        state = 'two_parent_merge_commit'
    return result(errors, head=head, parents=parents, state=state,
                  scope='main into PR6 branch only, never PR6 into main')


def current_states(root, context=None, task=None, pending=None):
    errors = []
    context = context if context is not None else read(root, E / 'context.json')
    task = task if task is not None else read(root, E / 'task_record.json')
    pending = pending if pending is not None else read(root, E / 'pending_decisions.json')
    for key, value in {'main': MAIN, 'PR6_start': START, 'PR5_merged': True, 'PR5_merge_commit': MAIN,
                       'm0_02_human_acceptance_status': 'accepted', 'scope_status': 'approved',
                       'scope_decisions': SC, 'subrequirement_count': 35,
                       'former_candidate_priorities': {'P1': 11, 'P2': 3, 'pending': 0},
                       'PR6_state': 'open', 'PR6_draft': True, 'PR6_merged': False,
                       'platform_direction_status': 'approved',
                       'target_client': ['Flutter', 'Dart', 'Android', 'iOS'],
                       'assessment_human_acceptance_status': 'not_reviewed'}.items():
        need(context.get(key) == value and type(context.get(key)) is type(value),
             'current context differs: ' + key, errors)
    for obj, label in ((context, 'context'), (task, 'task')):
        need(obj.get('pr_merge_authorization') is None and obj.get('next_task_authorization') is None,
             label + ': invented merge/downstream authorization', errors)
    for key, value in {'task_id': 'CR-APP-001-RECONCILE', 'baseline_main': MAIN, 'PR6_start': START,
                       'expected_merge_parents': [START, MAIN], 'documentation_status': 'completed',
                       'human_acceptance_status': 'not_reviewed', 'm0_02_final_acceptance_status': 'accepted',
                       'PR5_merged': True, 'PR6_state': 'open', 'PR6_draft': True, 'PR6_merged': False,
                       'implementation_status': 'not_applicable', 'business_tests': 'not_run',
                       'device_profile': 'not_run', 'deployment_status': 'not_run',
                       'downstream_started': False, 'flutter_project_created': False,
                       'cloud_operations': 'not_run', 'pending_user_decisions': APP}.items():
        need(task.get(key) == value and type(task.get(key)) is type(value), 'current task differs: ' + key, errors)
    for key in ('human_reviewer', 'human_accepted_at', 'human_acceptance_evidence'):
        need(task.get(key) is None, 'CR human acceptance self-approved: ' + key, errors)
    rows = pending.get('decisions', [])
    need([r.get('id') for r in rows] == APP, 'six exact APP pending decisions required', errors)
    for row in rows:
        need(row.get('status') == 'pending_user_approval' and all(row.get(k) is None for k in
             ('approved_by', 'approved_at', 'approval_evidence')), 'APP decision self-approved: ' + str(row.get('id')), errors)
    need(pending.get('SC04_replacement_approved') is False and pending.get('chosen_distribution_channels') == [],
         'SC04 replacement/channel choice invented', errors)
    risks = pending.get('risk_gates', [])
    need([r.get('id') for r in risks] == [f'B{i:02d}' if i < 8 else f'R{i:02d}' for i in range(1, 15)] and
         all(r.get('status') == 'open' for r in risks), 'inherited risk gates erased/closed', errors)
    return result(errors, M0_02='accepted', PR5='merged', SC_approved=6, subrequirements=35,
                  prior_candidates={'P1': 11, 'P2': 3, 'pending': 0}, APP_pending=6,
                  CR_human_acceptance='not_reviewed', merge_downstream_authorizations=None)


def activity_authority(root, documents=None):
    errors = []
    documents = documents if documents is not None else {
        p: (root / p).read_text(encoding='utf-8') for p in sorted(ACTIVE - {'CHATGPT_KNOWLEDGE_PACK.md'})}
    for name, text in documents.items():
        front = text.split('\n---\n', 1)[0]
        for token in ('CR-APP-001-RECONCILE', 'M0-02 accepted', 'PR #5 merged',
                      'SC-01～SC-06', '35条', '11 P1 / 3 P2 / 0 pending',
                      'Flutter + Dart', 'Android 与 iOS', 'FastAPI', 'Vue 3',
                      '奶油手绘UI', '黄色卫衣白兔', 'APP-DEC-01～06全部pending_user_approval',
                      '人工验收not_reviewed', 'Open / Draft / 未合并'):
            need(token in front, 'current activity authority missing: ' + name + ': ' + token, errors)
        need('历史' in text and '不得覆盖' in text, 'historical status precedence missing: ' + name, errors)
    return result(errors, current_activity_files=len(documents),
                  principle='Only declared current preface is authority; older not_reviewed/open states remain historical')


def protected_files(root, source_root):
    errors, protected, old_evidence = [], [], []
    main, start, base = tree(root, MAIN), tree(root, START), tree(root, BASE)
    for path, obj in main.items():
        if path in ACTIVE:
            continue
        local = root / path
        equal = local.is_file() and local.read_bytes() == obj['raw']
        need(equal, 'main protected file changed: ' + path, errors)
        protected.append({'path': path, 'sha256': sha(obj['raw']), 'unchanged': equal})
    for path, obj in start.items():
        if path.startswith((DIR / 'evidence').as_posix() + '/'):
            equal = (root / path).is_file() and (root / path).read_bytes() == obj['raw']
            need(equal, 'historical CR evidence changed: ' + path, errors)
            old_evidence.append({'path': path, 'sha256': sha(obj['raw']), 'unchanged': equal})
        elif path.startswith(DIR.as_posix() + '/') and path.endswith('.md'):
            need(obj['raw'] in (root / path).read_bytes(), 'original assessment body lost: ' + path, errors)
    conflict = read(root, E / 'conflict_resolution.json')
    need(conflict.get('expected_parents') == [START, MAIN] and conflict.get('conflict_count') == 5,
         'five-file ordinary merge evidence differs', errors)
    expected = {'CHANGELOG.md', 'CHATGPT_KNOWLEDGE_PACK.md', 'DECISION_LOG.md', 'PROJECT_PROGRESS.md', 'HANDOFF.md'}
    need({r.get('path') for r in conflict.get('files', [])} == expected, 'five conflict paths differ', errors)
    for path in sorted(expected - {'CHATGPT_KNOWLEDGE_PACK.md'}):
        historical = start[path]['raw']
        common = base[path]['raw']
        need(historical.count(common) == 1, 'shared baseline not uniquely preserved in PR6: ' + path, errors)
        before, after = historical.split(common, 1)
        actual = (root / path).read_bytes()
        need(main[path]['raw'] in actual and (not before or before in actual) and (not after or after in actual),
             'one branch history lost during conflict resolution: ' + path, errors)
    baseline = read(root, E / 'protection_baseline.json')
    original = {p.relative_to(source_root).as_posix(): sha(p.read_bytes()) for p in source_root.rglob('*') if p.is_file()}
    need(original == baseline['original_sources'] and len(original) == 34, 'original 34 source bytes changed', errors)
    observations = []
    for folder, prior in baseline['other_workspaces'].items():
        repo = Path(folder)
        same = all((repo / p).is_file() and sha((repo / p).read_bytes()) == digest for p, digest in prior['files'].items())
        state = old.git(repo, 'status', '--porcelain=v1', check=False)
        same = same and state.returncode == 0 and state.stdout.decode() == prior['status']
        same = same and old.git(repo, 'rev-parse', 'HEAD').stdout.decode().strip() == prior['head']
        need(same, 'other workspace changed: ' + folder, errors)
        observations.append({'workspace': folder, 'unchanged': same})
    return result(errors, main_protected_count=len(protected), main_protected_files=protected,
                  old_CR_evidence_count=len(old_evidence), old_CR_evidence=old_evidence,
                  original_sources=34, other_workspaces=observations, old_assessment_bodies_retained=7)


def official_additions(root, ledger=None):
    errors = []
    ledger = ledger if ledger is not None else read(root, E / 'official_sources.json')
    rows = {r.get('id'): r for r in ledger.get('sources', [])}
    need(set(rows) == {'OFF-R01', 'OFF-R02', 'OFF-R03'}, 'three official additions required', errors)
    domains = {'OFF-R01': 'developer.apple.com', 'OFF-R02': 'support.google.com', 'OFF-R03': 'developer.android.com'}
    for name, row in rows.items():
        need(urlsplit(row.get('url', '')).hostname == domains.get(name), 'new source is not primary: ' + str(name), errors)
        need(row.get('checked_on') == '2026-10-16' and bool(row.get('locator')) and bool(row.get('applicability')) and
             row.get('project_satisfaction_status') == 'not_verified', 'official verification confused with project qualification', errors)
    play = rows.get('OFF-R02', {})
    need(play.get('new_app_update_min_target_api') == 36 and play.get('existing_app_availability_min_target_api') == 35 and
         play.get('effective_on') == '2026-08-31', 'new app/update versus existing Play threshold lost', errors)
    need(play.get('extension_granted') is False and ledger.get('channel_selected') is False,
         'Play extension/channel falsely granted', errors)
    need(rows.get('OFF-R03', {}).get('target_api_is_min_os') is False, 'target SDK confused with minimum OS', errors)
    return result(errors, new_official_sources=3, checked_on='2026-10-16', channels_selected=False,
                  limitation='Primary pages actually read separately; this is an offline record check, not legal qualification')


def source_manifest(root):
    errors = []
    manifest = read(root, E / 'knowledge_sources.json')
    names = old.snapshot_sources(root)
    rows = manifest.get('sources', [])
    need([r.get('path') for r in rows] == names and len(rows) == 18, '18 authoritative source manifest differs', errors)
    for row in rows:
        path = root / row['path']
        need(row.get('raw_sha256') == sha(path.read_bytes()) and
             row.get('normalized_utf8_sha256') == sha(path.read_text(encoding='utf-8').encode()),
             'current source manifest hash stale: ' + row['path'], errors)
    need(manifest.get('main') == MAIN and manifest.get('PR6_start') == START,
         'current source provenance baselines differ', errors)
    return result(errors, source_count=18, historical_input_manifest_retained=True,
                  convention='Raw hashes and universal-newline UTF-8 hashes are distinct')


def reference_check(root):
    errors, count = [], 0
    for path in sorted((root / E).glob('*.json')):
        data = json.loads(path.read_text(encoding='utf-8'))
        def walk(obj):
            nonlocal count
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if key in {'path', 'repo_path', 'historical_task_record', 'historical_ledger_retained'} and isinstance(value, str):
                        # Git-path records in this task describe retained inputs/current files.
                        need((root / value).is_file(), 'new JSON local reference missing: ' + value, errors)
                        count += 1
                    walk(value)
            elif isinstance(obj, list):
                for value in obj:
                    walk(value)
        walk(data)
    return result(errors, new_local_references=count,
                  convention='Recorded inaccessible workspaces are observations; versioned input paths resolved separately')


def negative_probes(root, source_root):
    context, task, pending = [read(root, E / name) for name in ('context.json', 'task_record.json', 'pending_decisions.json')]
    results = []
    def state_probe(name, mutate, expected):
        c, t, p = deepcopy(context), deepcopy(task), deepcopy(pending)
        mutate(c, t, p)
        out = current_states(root, c, t, p)
        results.append({'case': name, 'passed': not out['passed'] and any(expected in e for e in out['errors']), 'detected_rules': out['errors']})
    state_probe('M0_acceptance_regression', lambda c,t,p:c.update(m0_02_human_acceptance_status='not_reviewed'), 'm0_02_human_acceptance_status')
    state_probe('PR5_merged_regression', lambda c,t,p:c.update(PR5_merged=False), 'PR5_merged')
    state_probe('SC_approval_regression', lambda c,t,p:c.update(scope_status='pending'), 'scope_status')
    state_probe('35_REQ_count_regression', lambda c,t,p:c.update(subrequirement_count=34), 'subrequirement_count')
    state_probe('candidate_priority_regression', lambda c,t,p:c.update(former_candidate_priorities={'P1':10,'P2':4,'pending':0}), 'former_candidate_priorities')
    state_probe('APP_decision_self_approved', lambda c,t,p:p['decisions'][1].update(status='approved'), 'APP decision self-approved')
    state_probe('SC04_replacement_self_approved', lambda c,t,p:p.update(SC04_replacement_approved=True), 'replacement/channel')
    state_probe('channel_chosen_without_authorization', lambda c,t,p:p.update(chosen_distribution_channels=['Google Play']), 'replacement/channel')
    state_probe('CR_human_acceptance_self_approved', lambda c,t,p:t.update(human_acceptance_status='accepted'), 'human_acceptance_status')
    state_probe('fake_human_reviewer', lambda c,t,p:t.update(human_reviewer='Codex'), 'CR human acceptance self-approved')
    state_probe('invented_merge_authorization', lambda c,t,p:t.update(pr_merge_authorization='approved'), 'invented merge/downstream')
    state_probe('invented_downstream_authorization', lambda c,t,p:t.update(next_task_authorization='approved'), 'invented merge/downstream')
    state_probe('fake_business_test_pass', lambda c,t,p:t.update(business_tests='passed'), 'business_tests')
    state_probe('PR6_ready_without_authorization', lambda c,t,p:c.update(PR6_draft=False), 'PR6_draft')
    state_probe('risk_gate_closed', lambda c,t,p:p['risk_gates'][0].update(status='resolved'), 'risk gates erased/closed')
    docs={p:(root/p).read_text(encoding='utf-8') for p in sorted(ACTIVE-{'CHATGPT_KNOWLEDGE_PACK.md'})}
    docs['HANDOFF.md']=docs['HANDOFF.md'].replace('M0-02 accepted','M0-02 not_reviewed',1)
    out=activity_authority(root,docs)
    results.append({'case':'historical_state_overwrites_current_authority','passed':not out['passed'] and any('M0-02 accepted' in e for e in out['errors']),'detected_rules':out['errors']})
    for name, mutate, rule in [
        ('project_qualification_falsely_passed',lambda d:d['sources'][0].update(project_satisfaction_status='passed'),'project qualification'),
        ('new_Play_app_uses_old_threshold',lambda d:d['sources'][1].update(new_app_update_min_target_api=35),'Play threshold'),
        ('target_API_misreported_as_min_OS',lambda d:d['sources'][2].update(target_api_is_min_os=True),'minimum OS')]:
        data=deepcopy(read(root,E/'official_sources.json'));mutate(data);out=official_additions(root,data)
        results.append({'case':name,'passed':not out['passed'] and any(rule in e for e in out['errors']),'detected_rules':out['errors']})
    original_reader=Path.read_bytes
    for name,target,rule in (
        ('protected_main_bytes_changed',root/'docs/requirements/DECISION_MATRIX.md','main protected file changed'),
        ('original_source_bytes_changed',source_root/'manifest_sha256.txt','original 34 source bytes changed')):
        def reader(path):
            raw=original_reader(path)
            return raw+b'\nIN_MEMORY_NEGATIVE' if path.resolve()==target.resolve() else raw
        with patch.object(Path,'read_bytes',new=reader):
            out=protected_files(root,source_root)
        results.append({'case':name,'passed':not out['passed'] and any(rule in e for e in out['errors']),'detected_rules':out['errors']})
    historical=m0.negative_probes(root)
    results.extend({'case':'M0_02:'+r['case'],'passed':r['passed'],'detected_rules':r.get('detected_rules',[])} for r in historical['probes'])
    return {'task_id':'CR-APP-001-RECONCILE','passed':all(r['passed'] for r in results),'probe_count':len(results),'probes':results,
            'isolation':'Deep copies in memory/path classification only; no original, protected evidence, or business data modified',
            'business_tests':'not_run'}


def run_checks(root, source_root, run):
    run('ordinary_merge_ordered_two_parent_lineage', lambda: merge_lineage(root))
    run('latest_main_and_original_CR_evidence_protected', lambda: protected_files(root, source_root))
    run('current_accepted_merged_pending_states_and_authorizations', lambda: current_states(root))
    run('current_activity_authority_cannot_regress_to_historical_snapshot', lambda: activity_authority(root))
    run('M0_02_35_REQ_exact_sources_and_priorities', lambda: m0.check_requirements(root))
    run('M0_02_six_approved_scope_policies', lambda: m0.check_approved_scope(root))
    run('M0_02_explicit_human_acceptance_and_separate_gates', lambda: m0.check_gates(root))
    run('three_new_primary_official_sources_and_conditional_scope', lambda: official_additions(root))
    run('18_current_sources_and_historical_provenance_layers', lambda: source_manifest(root))
    run('new_JSON_references_and_preserved_historical_observations', lambda: reference_check(root))
    negative=negative_probes(root, source_root)
    run('targeted_isolated_reconciliation_and_inherited_M0_negatives', lambda:result(
        [] if negative['passed'] else ['a negative control did not reject intended invalid state'], probe_count=negative['probe_count']))
    return negative
