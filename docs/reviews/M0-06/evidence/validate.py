"""Validate design artifacts and synthetic shapes; never runs an API/auth/DB engine."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,copy,hashlib,importlib.util,importlib.metadata,json,re,subprocess,sys
from jsonschema import Draft202012Validator,FormatChecker

sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[4]
OUT=ROOT/'docs/reviews/M0-06';EV=OUT/'evidence'
BASE='6e2dfae5b1ecd5cf05c7541d7087c8ab1cdb1091'
ACTIVE={'AGENTS.md','PROJECT_CONTEXT.md','PROJECT_PROGRESS.md','HANDOFF.md','CHANGELOG.md','CHATGPT_KNOWLEDGE_PACK.md'}
def need(ok,msg):
    if not ok:raise ValueError(msg)
def read(name):return json.loads((EV/name).read_text('utf-8'))
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def walk(value):
    yield value
    if isinstance(value,dict):
        for v in value.values():yield from walk(v)
    elif isinstance(value,list):
        for v in value:yield from walk(v)
def resolve(doc,ref):
    need(ref.startswith('#/'),'External/non-local reference not allowed in project schemas')
    target=doc
    for part in ref[2:].split('/'):target=target[part.replace('~1','/').replace('~0','~')]
    return target
def schema_validator(doc,name):
    return Draft202012Validator({'$schema':doc['$schema'],'$defs':doc['$defs'],'$ref':'#/$defs/'+name},format_checker=FormatChecker())

def check_sources(data):
    ids=[x['id'] for x in data['sources']]
    need(len(ids)==len(set(ids))==75,'Source count/uniqueness differs')
    for item in data['sources']:
        path=(ROOT/item['path']).resolve();need(path.is_relative_to(ROOT),'Source outside repository')
        raw=path.read_bytes();lines=raw.decode('utf-8-sig').splitlines()
        need(hashlib.sha256(raw).hexdigest()==item['raw_sha256'],'Source raw hash mismatch: '+item['id'])
        start,end=item['line_start'],item['line_end'];need(1<=start<=end<=len(lines),'Invalid source span')
        need('\n'.join(lines[start-1:end])==item['excerpt'],'Source excerpt mismatch: '+item['id'])

def check_operation_metadata(data,schemas,permissions):
    ops=data['operations'];need([o['id'] for o in ops]==[f'API-{i:03}' for i in range(1,52)],'51 unique operation IDs required')
    need(len({(o['method'],o['path']) for o in ops})==51,'Duplicate method/path')
    gates={x['id'] for x in data['gates']};need(len(gates)==8,'Implementation gates lost')
    for o in ops:
        need(o['path'].startswith('/api/v1/'),'Unexpected API version')
        need(o['method'] in {'GET','POST','PUT','PATCH','DELETE'},'Unsupported method')
        need(all(o[k] for k in ['title','permission_rules','identity_and_object_preconditions','state_preconditions','denial_semantics']),'Missing operation contract')
        need(set(o['permission_rules'])<=permissions,'Unknown PM rule')
        need(set(o['implementation_gates'])<=gates,'Unknown implementation gate')
        need(o['response_schema'] in schemas and (o['request_schema'] is None or o['request_schema'] in schemas),'Unknown schema')
        need(o['runtime_test']=='not_run' and o['contract_status']=='design_contract_with_explicit_gates','Runtime/production claim fabricated')
        if o['method'] in {'POST','PATCH'}:need(o['idempotency'] in {'operation_key','message_operation'},'Mutation lost operation identity')
        if o['method'] in {'PUT','DELETE'}:need(o['idempotency']=='natural_resource','Natural resource semantics lost')
        need(not any(x in o['path'] for x in ['/payments','/wallet','/drafts','/republish','/organizations','/votes','/read-receipts','/anonymous-identities','/identity-providers']), 'Unapproved/P2 route added')
    need(data['production_contract_frozen'] is False,'Production policy self-frozen')

def check_closed_shapes(doc):
    defs=doc['$defs'];need(len(defs)==68,'Schema denominator differs')
    Draft202012Validator.check_schema(doc)
    for name,schema in defs.items():
        Draft202012Validator.check_schema(schema)
        for part in walk(schema):
            if isinstance(part,dict) and part.get('type')=='object':need(part.get('additionalProperties') is False,'Open object in data schema: '+name)
            if isinstance(part,dict) and '$ref' in part:resolve(doc,part['$ref'])
    need(set(defs['AnonymousPostActor']['properties'])=={'kind','post_ref','display_name'},'Anonymous post identity fields enlarged')
    need(defs['MessageStored']['properties']['receipt']=={'const':'stored'},'ACK no longer means stored-only')
    need(defs['ReviewInput']['properties']['stars']=={'type':'integer','minimum':1,'maximum':5},'Approved stars changed')
    need(len(defs['PostInput']['properties']['category']['enum'])==7 and len(defs['PostInput']['properties']['topic']['enum'])==5,'Category/topic boundary changed')
    need('is_anonymous' in defs['PostInput']['required'],'Anonymous choice became implicit')
    need('is_anonymous' not in defs['PostRevisionInput']['properties'],'Undecided identity change writable')
    for name,schema in defs.items():
        if 'resource_version' in schema.get('properties',{}):
            need('resource_etag' in schema['required'] and 'pattern' in schema['properties']['resource_etag'],'Missing usable strong resource validator: '+name)
    need('details' in defs['PostView']['required'],'Classified public details projection absent')
    need(set(defs['UploadMetadataInput']['properties']['context_kind']['enum'])=={'new_post','post','conversation','self_verification'},'Pre-resource upload scopes missing')

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();output=a.output.resolve()
    if output.is_relative_to(ROOT):need(output.parent==EV and output.name in {'validation_preacceptance.json','validation_results.json'},'Refuse unexpected repository write')
    spec=importlib.util.spec_from_file_location('original_m001_checks',ROOT/'scripts/check_m0_01.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    base=old.git_tree(ROOT,BASE)
    files=sorted(x.decode('utf-8') for x in git('ls-files','--cached','--others','--exclude-standard','-z').split(b'\0') if x)
    results=[]
    def check(name,fn):
        try:
            details=fn() or {}
            if isinstance(details,dict) and 'passed' in details:need(details['passed'],'Original check failed: '+str(details.get('errors')))
            results.append({'name':name,'status':'passed','details':details})
        except Exception as e:results.append({'name':name,'status':'failed','error':str(e)})
    def scope():
        changed=[]
        for name,item in base.items():
            need((ROOT/name).is_file(),'Baseline deleted: '+name);raw=(ROOT/name).read_bytes()
            if raw!=item['raw']:
                changed.append(name);need(name in ACTIVE,'Frozen file changed: '+name)
                if name!='CHATGPT_KNOWLEDGE_PACK.md':need(raw.endswith(item['raw']),'Historical active body rewritten')
        need(set(changed)==ACTIVE,'Wrong active file set')
        new=sorted(set(files)-set(base));need(all(n.startswith('docs/reviews/M0-06/') and Path(n).suffix in {'.md','.json','.py'} for n in new),'New file outside scope')
        return {'baseline_files':len(base),'unchanged_baseline_files':len(base)-len(changed),'changed_active_files':changed,'new_files':new,'old_active_bodies_byte_preserved':5}
    check('scope_frozen_sources_assets_and_historical_bytes',scope)
    source=read('source_register.json');reg=read('operation_register.json');schema=json.loads((OUT/'contract_schemas.json').read_text('utf-8'));oas=json.loads((OUT/'openapi.design.json').read_text('utf-8'))
    pm=json.loads((ROOT/'docs/reviews/M0-05/evidence/policy_register.json').read_text('utf-8'));permissions={r['id'] for r in pm['rules']}
    check('source_spans_raw_hashes_and_approved_predecessor',lambda:(check_sources(source) or {'sources':75,'predecessor_PR19':'merged_at_recorded_base'}))
    def operations():
        check_operation_metadata(reg,schema['$defs'],permissions)
        return {'http_operations':51,'implementation_gates':8,'permissions_referenced':len({x for o in reg['operations'] for x in o['permission_rules']})}
    check('operation_auth_state_fields_idempotency_and_gates',operations)
    check('draft202012_schema_meta_closed_objects_and_privacy',lambda:(check_closed_shapes(schema) or {'schemas':68,'closed_objects':True,'anonymous_identity':'local_only','ACK':'stored_not_read'}))
    def oas_structure():
        official=(EV/'official_openapi31_structure_schema.json').read_bytes();need(hashlib.sha256(official).hexdigest()=='da01ba28852cac0de53893797cb8d1942bc3b05084f526dcc216717dec314ed0','Official OAS schema bytes differ')
        errors=list(Draft202012Validator(json.loads(official)).iter_errors(oas));need(not errors,'Official OAS structure errors: '+'; '.join(f"{list(e.path)}: {e.message}" for e in errors[:6]))
        need(oas['openapi']=='3.1.1' and oas['x-parent-commit']==BASE,'OAS version/base drift')
        def converted(value):
            if isinstance(value,dict):return {k:(v.replace('#/$defs/','#/components/schemas/') if k=='$ref' and isinstance(v,str) else converted(v)) for k,v in value.items()}
            if isinstance(value,list):return [converted(x) for x in value]
            return value
        need(oas['components']['schemas']==converted(schema['$defs']),'OAS schemas differ from standalone source')
        known=[]
        for path,methods in oas['paths'].items():
            expected=set(re.findall(r'\{([^}]+)\}',path))
            for method,o in methods.items():
                known.append(o['operationId']);need(o['security']==[{'CurrentSession':[]}],'Operation auth omitted')
                actual={x['name'] for x in o['parameters'] if x['in']=='path'};need(actual==expected and all(x['required'] for x in o['parameters'] if x['in']=='path'),'Path parameters disagree')
                row=next(x for x in reg['operations'] if x['id']==o['operationId'])
                need(row['path']==path and row['method'].lower()==method,'Registry/OAS operation differs')
                need(o['x-permission-rules']==row['permission_rules'] and o['x-implementation-gates']==row['implementation_gates'] and o['x-idempotency']==row['idempotency'],'Registry/OAS security metadata differs')
                if row['optimistic_version_required']:need(any(x['in']=='header' and x['name']=='If-Match' and x['required'] for x in o['parameters']),'Version precondition missing')
                if row['idempotency']=='operation_key':need(any(x['in']=='header' and x['name']=='Idempotency-Key' and x['required'] for x in o['parameters']),'Idempotency header missing')
                for n in walk(o):
                    if isinstance(n,dict) and '$ref' in n:resolve(oas,n['$ref'])
        need(set(known)=={o['id'] for o in reg['operations']} and len(known)==51,'OAS operation inventory differs')
        return {'official_structure_schema':'passed','operations':51,'path_parameter_and_metadata_check':'passed','dedicated_openapi_semantic_linter':'not_installed_not_claimed'}
    check('official_openapi31_structure_refs_paths_and_metadata',oas_structure)
    def examples():
        rows=read('synthetic_examples.json')['examples'];need(len(rows)==68 and {r['schema'] for r in rows}==set(schema['$defs']),'One example per schema required')
        failures=[]
        for r in rows:
            errors=list(schema_validator(schema,r['schema']).iter_errors(r['value']))
            if errors:failures.append({'schema':r['schema'],'paths':[list(e.path) for e in errors[:3]]})
        need(not failures,'Synthetic positive shape failures: '+str(failures))
        extra=read('synthetic_upload_scope_examples.json')['examples'];need(len(extra)==2,'Pre-resource upload example count differs')
        for r in extra:need(schema_validator(schema,r['schema']).is_valid(r['value']),'Valid pre-resource upload scope rejected')
        return {'synthetic_schema_examples':68,'pre_resource_upload_scope_examples':2,'valid_total':70,'live_API_requests':0}
    check('synthetic_positive_request_response_and_ws_shapes',examples)
    def negative_shapes():
        cases=read('negative_schema_examples.json')['cases'];need(len(cases)==47,'Negative shape denominator differs');bad=[]
        for c in cases:
            if schema_validator(schema,c['schema']).is_valid(c['value']):bad.append(c['id'])
        need(not bad,'Negative shapes accepted: '+str(bad))
        return {'synthetic_negative_shapes':47,'rejected':47,'purposes':[{'id':c['id'],'schema':c['schema'],'purpose':c['purpose']} for c in cases],'runtime_security_tests':'not_run'}
    check('meaningful_synthetic_privacy_and_contract_rejections',negative_shapes)
    def states_and_coverage():
        st=read('state_machine_register.json');walks=read('walkthroughs.json');cover=read('requirement_coverage.json')
        need(len(st['transitions'])==23 and len({t['id'] for t in st['transitions']})==23,'State denominator/ID drift')
        need(all(t['permission_rule'] in permissions and t['guards'] and t['invariant'] for t in st['transitions']),'State guard/PM missing')
        need(st['business_runtime_tests']=='not_run' and walks['runtime_tests']=='not_run','State/walkthrough executed claim')
        need(len(walks['cases'])==40 and all(c['runtime_test']=='not_run' and c['review_method']=='source_bound_contract_walkthrough' for c in walks['cases']),'Walkthrough count/status drift')
        ids={o['id'] for o in reg['operations']};need(all(set(c['operations'])<=ids for c in walks['cases']),'Unknown scenario operation')
        original=json.loads((ROOT/'docs/reviews/M0-02/evidence/subrequirements.json').read_text('utf-8'))['requirements'];need({r['req_id'] for r in cover['rows']}=={r['id'] for r in original} and len(cover['rows'])==35,'Stable requirement mapping changed')
        need(all(set(r['operations'])<=ids and r['implementation']=='not_started' and r['runtime_test']=='not_run' for r in cover['rows']),'Coverage claim/operation wrong')
        for r in cover['rows']:
            if r['status'].startswith('P2') or r['parent_d']=='D020':need(not r['operations'],'P2/platform-pending route frozen')
        return {'state_transitions':23,'written_contract_scenarios':40,'stable_requirement_rows':35,'business_tests':'not_run'}
    check('state_guards_written_scenarios_and_35_requirement_mapping',states_and_coverage)
    def readable_tables():
        http=(OUT/'HTTP_AND_DTO_CONTRACT.md').read_text('utf-8');trace=(OUT/'SOURCE_AND_REQUIREMENT_TRACEABILITY.md').read_text('utf-8');scene=(OUT/'SCENARIO_WALKTHROUGHS.md').read_text('utf-8')
        for r in reg['operations']:
            line=next((l for l in http.splitlines() if l.startswith('| '+r['id']+' |')),'')
            need(all(str(r[k]) in line for k in ['method','path','title','response_schema','identity_and_object_preconditions','state_preconditions','idempotency']),'Readable operation differs: '+r['id'])
        for s in source['sources']:
            line=next((l for l in trace.splitlines() if l.startswith('| '+s['id']+' |')),'');need(hashlib.sha256(s['excerpt'].encode()).hexdigest()[:16] in line,'Readable source hash differs')
        for c in read('walkthroughs.json')['cases']:
            need(any(l.startswith('| '+c['id']+' ') and c['expected_contract_result'] in l for l in scene.splitlines()),'Readable scenario differs')
        return {'operation_table':51,'source_table':75,'written_scenarios':40}
    check('readable_contracts_match_machine_registers',readable_tables)
    def error_contract():
        rows=read('error_contract.json')['codes'];allowed=set(schema['$defs']['Error']['properties']['error']['properties']['code']['enum'])
        need({r['code'] for r in rows}==allowed and len(rows)==11,'Error code mapping differs')
        need(next(r for r in rows if r['code']=='RESOURCE_UNAVAILABLE')['http_status']==404,'Private existence error changed')
        need(next(r for r in rows if r['code']=='VERSION_CONFLICT')['http_status']==412,'Precondition status changed')
        return {'error_codes':11,'retryability':'bounded_and_current_auth_required'}
    check('error_http_and_bounded_retry_contract',error_contract)
    def gates_and_status():
        p=json.loads((ROOT/'docs/reviews/CR-APP-001/evidence/reconcile/pending_decisions.json').read_text('utf-8'));need(len(p['decisions'])==6 and all(x['status']=='pending_user_approval' for x in p['decisions']),'APP decision self-approved');need(len(p['risk_gates'])==14 and all(x['status']=='open' for x in p['risk_gates']),'Risk closed')
        task,acc=read('task_record.json'),read('acceptance_record.json')
        need(task['parent_commit']==BASE and task['dependency_pr_merged'] and task['pr_base']=='main','Merged predecessor/base not recorded')
        need(task['merge_authorized'] and task['merge_authorization_text']=='没合并的就帮我合并了吧','Current merge authorization missing')
        need(not task['next_task_authorized'] and task['actual_people_assigned'] is None and task['production_policy_frozen'] is False,'Unauthorized next task/person/policy')
        need(task['business_implementation']=='not_started' and all(task[k]=='not_run' for k in ['business_tests','device_tests','deployment']),'Runtime claims fabricated')
        need(task['independent_human_review']=='not_reviewed' and acc['independent_human_review'] is False and acc['new_product_or_sensitive_policy_approved'] is False and acc['runtime_or_release_accepted'] is False,'Delegation expanded')
        need(acc['status'] in {'pending','accepted_by_delegated_assistant'},'Unknown acceptance')
        if acc['status']=='accepted_by_delegated_assistant':
            need(acc['reviewer']=='Codex assistant' and task['reviewer']=='Codex assistant','Wrong delegated reviewer')
            need(task['delegated_acceptance']==acc['status'] and not acc['blocking_document_findings'],'Acceptance with document blocker')
            path=ROOT/acc['validation_basis']['path'];need(hashlib.sha256(path.read_bytes()).hexdigest()==acc['validation_basis']['sha256'],'Acceptance basis changed')
            before=json.loads(path.read_text('utf-8'));need(before['all_passed'],'Acceptance basis not passed')
        return {'APP_pending':6,'risks_open':14,'delegated_acceptance':acc['status'],'merge':'explicitly_authorized','next_task':'not_authorized'}
    check('platform_human_delegation_and_merge_scope',gates_and_status)
    def protection():
        x=read('protected_workspaces.json');need(x['repositories_checked']==15 and x['original_source_files_checked']==34,'Protected source denominator changed')
        need(x['content_mtime_HEAD_and_local_status_unchanged'] and not x['changed_workspaces'] and x['before_manifest_sha256']==x['after_manifest_sha256'],'Existing workspace changed')
        merged=read('predecessor_merge_record.json');need(merged['merged'] and merged['merge_commit']==BASE and merged['reviewed_head']=='edbbd43d6e90f9ef36be8784b47c5354998daa19','Predecessor merge evidence changed')
        need(merged['merge_authorization_text']=='没合并的就帮我合并了吧' and merged['independent_APPROVE_review'] is False,'Predecessor approval scope invented')
        return {'existing_workspaces':15,'tracked_files':x['tracked_files_checked'],'original_source_files':34,'local_state':'unchanged','remote_PR19':'authorized_merge_recorded'}
    check('existing_workspaces_sources_and_authorized_predecessor_merge',protection)
    check('all_repository_json_syntax',lambda:{'json_files':sum(json.loads((ROOT/n).read_text('utf-8-sig')) is not None for n in files if n.endswith('.json'))})
    check('original_18_knowledge_sources_body_hashes',lambda:old.check_knowledge_pack(ROOT))
    check('original_markdown_local_links_and_anchors',lambda:old.check_markdown_links(ROOT,files))
    changed=[n for n in files if n not in base or (ROOT/n).read_bytes()!=base[n]['raw']]
    check('original_secret_and_private_data_patterns',lambda:old.check_sensitive_files(ROOT,changed))
    def git_checks():
        for args in [('diff','--check'),('diff','--cached','--check'),('diff',BASE,'--check')]:git('-c','core.whitespace=blank-at-eol,space-before-tab,cr-at-eol',*args)
        git('fsck','--full','--no-dangling');return {'diff':'passed','objects':'passed'}
    check('git_diff_and_integrity',git_checks)
    result={'task':'M0-06','executed_at_utc':datetime.now(timezone.utc).isoformat(),'execution_head':git('rev-parse','HEAD').decode().strip(),'worktree_changes_present':bool(git('status','--porcelain')),
        'python':sys.version.split()[0],'jsonschema':importlib.metadata.version('jsonschema'),'checks':results,'passed':sum(c['status']=='passed' for c in results),'total':len(results),'all_passed':all(c['status']=='passed' for c in results),
        'limitations':['synthetic schema shapes and source-bound written walkthroughs only','no real HTTP/WS/authorization/MFA/file/DB-concurrency tests','no independent human or release acceptance']}
    output.parent.mkdir(parents=True,exist_ok=True);output.write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
    print(json.dumps({'passed':result['passed'],'total':result['total'],'all_passed':result['all_passed'],'failures':[c for c in results if c['status']=='failed'],'output':str(output)},ensure_ascii=False))
    raise SystemExit(0 if result['all_passed'] else 1)
if __name__=='__main__':main()
