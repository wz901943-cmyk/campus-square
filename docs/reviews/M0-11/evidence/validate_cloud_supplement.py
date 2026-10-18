#!/usr/bin/env python3
"""Audit this document supplement; historical runtime evidence is not a fresh build."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import ast
import hashlib
import io
import json
import re
import subprocess
import sys

R = Path(__file__).resolve().parents[4]
E = Path(__file__).parent
BASE = 'f76f30f0ebe374545dbfde3ef8c22a3c219f3241'
STATUS = 'engineering_scope_accepted_ios_simulator_build_verified'
MARKER = '<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->'
ROOT_PREFIX = ['AGENTS.md','PROJECT_CONTEXT.md','DECISION_LOG.md','PROJECT_PROGRESS.md',
               'HANDOFF.md','CHANGELOG.md','README.md']
DOC_PREFIX = ['README.md','ACCEPTANCE.md','VALIDATION_REPORT.md','TOOLCHAIN_AND_LOCKS.md','REPRODUCTION.md']
PREFIX = ROOT_PREFIX+['docs/reviews/M0-11/'+n for n in DOC_PREFIX]
NEW = ['docs/reviews/M0-11/CLOUD_IOS_BUILD.md']+[
    'docs/reviews/M0-11/evidence/'+n for n in ['cloud_ios_source_register.json',
    'cloud_ios_artifact_inspection.json','cloud_ios_artifact_file_manifest.json',
    'cloud_ios_build_record.json','cloud_ios_review_record.json','cloud_ios_validation_results.json',
    'inspect_ios_artifact.py','validate_cloud_supplement.py']]


def git(*args):
    return subprocess.check_output(['git',*args], cwd=R)


def j(name):
    return json.loads((E/name).read_text('utf8'))


def sha(body):
    return hashlib.sha256(body).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--historical-output', type=Path, required=True)
    parser.add_argument('--source-dir', type=Path)
    parser.add_argument('--artifact-inspection', type=Path)
    parser.add_argument('--local-baseline', type=Path)
    args = parser.parse_args()
    checks = []
    names = [x for x in git('ls-files','--cached','--others','--exclude-standard','-z').decode().split('\0') if x]
    oldnames = [x for x in git('ls-tree','-r','--name-only','-z',BASE).decode().split('\0') if x]

    def check(name, fn):
        try:
            details = fn()
            checks.append({'name':name,'passed':True,'details':details})
        except Exception as exc:
            checks.append({'name':name,'passed':False,'error':str(exc)})

    def frozen():
        payload = ('\n'.join(BASE+':'+n for n in oldnames)+'\n').encode()
        result = subprocess.run(['git','cat-file','--batch'],cwd=R,input=payload,capture_output=True,check=True)
        reader = io.BytesIO(result.stdout)
        frozen_names = [n for n in oldnames if n not in PREFIX and n != 'CHATGPT_KNOWLEDGE_PACK.md']
        hashed = subprocess.run(['git','hash-object','--stdin-paths'], cwd=R,
                                input=('\n'.join(frozen_names)+'\n').encode(),
                                capture_output=True, check=True).stdout.decode().splitlines()
        assert len(hashed)==len(frozen_names)
        canonical = dict(zip(frozen_names,hashed))
        local_baseline = json.loads(args.local_baseline.read_text('utf8')) if args.local_baseline else None
        raw_checked = 0
        unchanged = 0
        for name in oldnames:
            header = reader.readline().decode().split()
            assert header[1]=='blob', name
            old = reader.read(int(header[2])); assert reader.read(1)==b'\n'
            current = (R/name).read_bytes()
            if name in PREFIX:
                assert current.endswith(old) and MARKER.encode() in current[:10000], name
            elif name != 'CHATGPT_KNOWLEDGE_PACK.md':
                # Existing M0-11 working files may contain CRLF while their Git blobs use LF.
                # Compare Git-filtered content; with a local baseline also preserve exact raw bytes.
                assert canonical[name]==header[0], name
                if local_baseline is not None:
                    assert sha(current)==local_baseline[name], name
                    raw_checked += 1
                unchanged += 1
        return {'unchanged_prior_files':unchanged,'prior_bodies_preserved':len(PREFIX),
                'raw_worktree_files_rechecked_against_local_baseline':raw_checked,
                'application_and_locks_changed':False,'compiled_source_commit':BASE}
    check('prior_source_and_body_preservation', frozen)

    def scope():
        added = set(names)-set(oldnames)
        assert added==set(NEW), sorted(added.symmetric_difference(NEW))
        for name in names:
            if name in NEW:
                assert not name.endswith(('.zip','.png','.apk','.ipa','.p12','.pem','.key'))
        return {'modified_prior_files':len(PREFIX)+1,'new_files':len(NEW),
                'new_runtime_or_workflow_files':0,'raw_screenshots_or_artifact_uploaded':False}
    check('exact_document_only_delta', scope)

    def build():
        b = j('cloud_ios_build_record.json')
        assert b['status']==STATUS and b['compiled_input_head']==BASE
        assert b['command']=='flutter build ios --debug --simulator'
        assert b['ios_native_simulator_compile']=='passed'
        assert b['build_id']=='6ad4abdb7550aed8108fcf12'
        assert (b['flutter_version'],b['dart_version'],b['xcode_version'],b['xcode_build'],b['cocoapods_version'])==('3.47.5','3.13.4','26.6','17F113','1.16.2')
        local = j('toolchain_and_inputs.json')['flutter']
        assert b['flutter_version']==local['frameworkVersion'] and b['dart_version']==local['dartSdkVersion']
        assert b['cloud_framework_revision'] is None and b['cloud_engine_revision'] is None
        assert b['macos_full_runtime_version'] is None and b['cloud_lockfile_before_after_comparison']=='not_verified'
        assert b['second_clean_cloud_build']=='not_run' and not b['full_raw_logs_archived']
        assert b['billing_minutes_verified'] is None and not b['free_balance_independently_verified']
        return {'version_numbers_match_local':True,'exact_cloud_revisions_claimed':False,
                'clean_cloud_reproduction_claimed':False,'new_cloud_build':False}
    check('cloud_build_input_versions_and_limits', build)

    def artifact():
        a = j('cloud_ios_artifact_inspection.json')
        b = j('cloud_ios_build_record.json')
        files = j('cloud_ios_artifact_file_manifest.json')
        assert a['archive_sha256']==b['artifact_sha256']=='ba997b71fe2541e44188384842cbabb85146feab5c951899f142e25d77ffbbdc'
        assert a['archive_bytes']==b['artifact_bytes']==42299437
        assert a['zip_crc_all_entries']=='passed' and len(files)==b['artifact_file_count']==54
        assert sum(x['bytes'] for x in files)==a['uncompressed_bytes']
        assert len({x['path'] for x in files})==len(files)
        for binary in a['macho_binaries']:
            assert {x['cpu'] for x in binary['architectures']}=={'arm64','x86_64'}
            assert binary['sha256']==next(x['sha256'] for x in files if x['path']==binary['path'])
            for arch in binary['architectures']:
                assert arch['build_versions'] and all(v['platform_code']==7 for v in arch['build_versions'])
        runner = next(x['values'] for x in a['plists'] if x['path']=='Runner.app/Info.plist')
        assert runner['DTPlatformName']=='iphonesimulator' and runner['DTXcodeBuild']=='17F113'
        assert not a['archive_contents_extracted_or_executed']
        reverified = False
        if args.artifact_inspection:
            fresh = json.loads(args.artifact_inspection.read_text('utf8'))
            for key in ['archive_sha256','archive_bytes','plists','macho_binaries','runner_simulator_platform_verified']:
                assert fresh[key]==a[key], key
            assert fresh['files']==files
            reverified = True
        return {'file_manifest':len(files),'mach_o_binaries':len(a['macho_binaries']),
                'simulator_platform_code':7,'fresh_local_inspection_compared':reverified}
    check('artifact_manifest_binary_platform_and_local_reinspection', artifact)

    def sources():
        s = j('cloud_ios_source_register.json')
        assert len(s['screenshots'])==4 and not s['raw_screenshot_bytes_uploaded']
        assert not s['full_raw_logs_archived'] and not s['source_text_instructions_executed']
        actual = 0
        for image in s['screenshots']:
            assert image['storage']=='local_only' and re.fullmatch('[a-f0-9]{64}', image['sha256'])
            assert image['locator'].startswith('ios-cloud-build-1/') and '..' not in Path(image['locator']).parts
            if args.source_dir:
                relative = image['locator'].removeprefix('ios-cloud-build-1/')
                assert sha((args.source_dir/relative).read_bytes())==image['sha256'], relative
                actual += 1
        return {'source_screenshots':4,'original_image_hashes_reverified_locally':actual,
                'authenticated_provider_provenance_claimed':False}
    check('source_register_and_local_original_image_hashes', sources)

    def acceptance():
        r = j('cloud_ios_review_record.json'); b = j('cloud_ios_build_record.json')
        assert r['current_status']==STATUS and r['compiled_input_head']==BASE
        assert r['outcome']=='accepted_by_delegated_assistant_with_evidence_limits'
        assert r['independent_human_review']=='not_reviewed'
        for key in ['github_approve_submitted','overall_m0_approval','release_approval','merge_authorized','m0_12_started','current_document_head_compile_claimed']:
            assert r[key] is False, key
        assert r['draft_required']
        assert b['business_cases_executed']==0 and b['planned_business_cases_not_run']==241
        for key in ['later_tasks_started','cloud_rebuild_triggered_during_supplement','new_paid_or_apple_access_authorized','continuous_ci_authorized_by_this_supplement']:
            assert b[key] is False, key
        assert b['simulator_launch']=='not_verified' and b['physical_device_test']=='not_run' and b['testflight']=='not_run'
        for name in ROOT_PREFIX:
            top = (R/name).read_text('utf8').split(MARKER)[0]
            assert STATUS in top and '241' in top and '不进入M0-12' in top and '不合并' in top, name
        return {'engineering_scope':'accepted_with_limits','business_cases_not_run':241,
                'overall_m0_or_release_approval':False,'merge_authorized':False,'m0_12_started':False}
    check('acceptance_and_stage_boundaries', acceptance)

    def knowledge():
        tree = ast.parse((R/'scripts/build_chatgpt_pack.py').read_text('utf8'))
        paths = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SOURCES' for t in n.targets))
        assert len(paths)==18
        pack = (R/'CHATGPT_KNOWLEDGE_PACK.md').read_text('utf8')
        for name in paths:
            body = (R/name).read_text('utf8')
            assert name+' SHA256 前16位: '+sha(body.encode())[:16] in pack, name
        for name in ROOT_PREFIX:
            assert STATUS in (R/name).read_text('utf8').split(MARKER)[0]
        return {'knowledge_source_count':18,'new_source_paths':0,'source_hashes_match':True}
    check('current_governance_and_knowledge_index', knowledge)

    def links_and_json():
        count = 0
        for name in PREFIX+NEW:
            if name.endswith('.json'):
                json.loads((R/name).read_text('utf8'))
            if not name.endswith('.md'):
                continue
            text = (R/name).read_text('utf8').split(MARKER)[0]
            for target in re.findall(r'\]\(([^)]+)\)',text):
                target = target.strip('<>').split('#')[0]
                if not target or re.match(r'^[a-zA-Z]+:',target):
                    continue
                assert ((R/name).parent/target).is_file(), (name,target)
                count += 1
        return {'current_local_links':count,'new_json_parse':'passed'}
    check('current_links_and_json_parse', links_and_json)

    def historical():
        p = subprocess.run([sys.executable,'-B',str(E/'validate.py'),'--output',str(args.historical_output)],cwd=R,capture_output=True,text=True,encoding='utf8')
        report = json.loads(args.historical_output.read_text('utf8'))
        assert p.returncode==0 and report['all_passed'] and report['passed']==report['total']==12, p.stdout+p.stderr
        assert report['ios_native_build']=='not_run'
        return {'original_integrity_checks_passed':12,'original_integrity_checks_total':12,
                'original_pending_fields':'historical local-only records; current cloud state is in this supplement',
                'runtime_builds_rerun':False}
    check('unchanged_historical_engineering_audit', historical)

    def hygiene():
        patterns = [r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',r'ghp_[A-Za-z0-9]{30,}',r'AKIA[A-Z0-9]{16}',r'sk-[A-Za-z0-9]{32,}']
        for name in PREFIX+NEW+['CHATGPT_KNOWLEDGE_PACK.md']:
            text = (R/name).read_text('utf8')
            for pattern in patterns:
                assert not re.search(pattern,text), name
        subprocess.run(['git','-c','core.whitespace=cr-at-eol','diff','--check',BASE],cwd=R,capture_output=True,check=True)
        subprocess.run(['git','fsck','--no-reflogs'],cwd=R,capture_output=True,check=True)
        return {'source_secret_patterns':0,'whitespace':'passed','git_objects':'passed',
                'scope':'targeted pattern scan; not a comprehensive secret scanner'}
    check('source_hygiene_whitespace_and_git_objects', hygiene)

    result = {'task':'M0-11 cloud simulator evidence supplement',
              'executed_at_utc':datetime.now(timezone.utc).isoformat(),
              'execution_head':git('rev-parse','HEAD').decode().strip(),
              'compiled_input_head':BASE,'current_status':STATUS,
              'worktree_changes_present':bool(git('status','--porcelain')),
              'checks':checks,'passed':sum(x['passed'] for x in checks),'total':len(checks),
              'all_passed':all(x['passed'] for x in checks),'new_cloud_build_triggered':False,
              'github_ci_rerun_claimed':False,'merge_authorized':False}
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:result[k] for k in ['passed','total','all_passed']}))
    print(json.dumps([x for x in checks if not x['passed']],ensure_ascii=False))
    return 0 if result['all_passed'] else 1


if __name__=='__main__':
    sys.exit(main())
