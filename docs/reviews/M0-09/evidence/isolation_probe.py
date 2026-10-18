"""Audit non-runnable environment plans, never connect or resolve a secret.

The mutations test this static audit only, not Docker, IAM, authentication or networking.
"""
import copy, re

PROFILE_KEYS={'environment','status','enabled','deployment_allowed','account_or_project_id','region','actual_host','actual_domain','planned_compute_boundary','vm_or_engine_ref','network_namespace','database_namespace','broker_namespace','cache_namespace','public_app_binding','database_host_ports_published','redis_host_ports_published','data_policy','import_production_data','third_party_egress_enabled','cloud_mutation_authorized','storage_zones','backup_vault_ref','secret_refs'}

def require(ok,message):
    if not ok: raise ValueError(message)

def audit(plan,contract):
    require(plan['purpose']=='m0_09_isolation_design' and plan['runtime_created'] is False,'Not a design-only plan')
    profiles=plan['profiles']
    require([p['environment'] for p in profiles]==['dev','test','prod'],'Missing, duplicated or unknown environment')
    require(plan['no_cross_environment_routes'] is True and plan['production_outside_development_test_compute'] is True,'Missing separation boundary')
    seen=set()
    for p in profiles:
        env=p['environment']; prefix='PLAN_'+env.upper()+'_'
        require(set(p)==PROFILE_KEYS,'Unexpected or missing profile property')
        require(p['status']=='design_only_not_provisioned','Readiness invented')
        require(all(p[k] is False for k in ['enabled','deployment_allowed','database_host_ports_published','redis_host_ports_published','import_production_data','third_party_egress_enabled','cloud_mutation_authorized']),'Enabled operation, host exposure or data import')
        require(all(p[k] is None for k in ['account_or_project_id','region','actual_host','actual_domain']),'Actual resource appeared in a non-runnable template')
        require(p['data_policy']==('real_data_blocked_until_all_gates' if env=='prod' else 'synthetic_only'),'Real-data gate missing')
        require(p['public_app_binding']==('approved_HTTPS_ingress_only' if env=='prod' else 'loopback_only_if_authorized'),'Ingress widened')
        require(p['planned_compute_boundary']==('separate_production_account_project_and_host' if env=='prod' else 'separate_local_Linux_VM_or_engine'),'Compute boundary weakened')
        for k,stem in [('network_namespace','network'),('database_namespace','db'),('broker_namespace','broker'),('cache_namespace','cache')]:
            require(p[k]==f'campus_{env}_{stem}_plan','Namespace mixed or unqualified')
            require(p[k] not in seen,'Shared namespace'); seen.add(p[k])
        require(set(p['secret_refs'])==set(contract['secret_slots']),'Missing/unexpected secret purpose')
        require(set(p['storage_zones'])==set(contract['storage_zones']),'Missing/unexpected storage zone')
        refs=[p['vm_or_engine_ref'],p['backup_vault_ref'],*p['secret_refs'].values(),*p['storage_zones'].values()]
        for ref in refs:
            require(isinstance(ref,str) and re.fullmatch('<'+prefix+'[A-Z0-9_]+_REF>',ref) is not None,'Plaintext/foreign reference')
            require(ref not in seen,'Shared reference across environment or purpose'); seen.add(ref)
    require(contract['deployment_allowed'] is False and contract['no_actual_credentials'] is True and contract['production_template_is_not_a_deployment_config'] is True,'Contract operation gate widened')
    return dict(profiles=3,secret_reference_slots_per_environment=len(contract['secret_slots']),real_secret_resolution=False,network_IAM_runtime_test=False)

def execute_probes(plan,contract):
    results=[]
    def case(name,fn=None):
        p=copy.deepcopy(plan); c=copy.deepcopy(contract)
        if fn: fn(p,c)
        try: audit(p,c); rejected=False
        except (ValueError,KeyError,TypeError): rejected=True
        results.append(dict(name=name,expected='rejected' if fn else 'accepted',actual='rejected' if rejected else 'accepted',passed=rejected==bool(fn),method='static_plan_audit_only'))
    case('baseline_three_disabled_profiles')
    for key in ['enabled','deployment_allowed','database_host_ports_published','redis_host_ports_published','import_production_data','third_party_egress_enabled','cloud_mutation_authorized']:
        case('dev_'+key,lambda p,c,k=key:p['profiles'][0].__setitem__(k,True))
    for key in ['account_or_project_id','region','actual_host','actual_domain']:
        case('actual_'+key,lambda p,c,k=key:p['profiles'][0].__setitem__(k,'unapproved-target'))
    for key in ['network_namespace','database_namespace','broker_namespace','cache_namespace','vm_or_engine_ref','backup_vault_ref']:
        case('cross_env_'+key,lambda p,c,k=key:p['profiles'][1].__setitem__(k,p['profiles'][0][k]))
    case('unknown_environment',lambda p,c:p['profiles'][1].__setitem__('environment','unknown'))
    case('prod_missing',lambda p,c:p['profiles'].pop())
    case('duplicate_profile',lambda p,c:p['profiles'].append(copy.deepcopy(p['profiles'][0])))
    case('production_enabled',lambda p,c:p['profiles'][2].__setitem__('enabled',True))
    case('data_policy_weakened',lambda p,c:p['profiles'][0].__setitem__('data_policy','production_copy'))
    case('runtime_ready_claim',lambda p,c:p['profiles'][0].__setitem__('status','ready'))
    case('secret_cross_env',lambda p,c:p['profiles'][1]['secret_refs'].__setitem__('db_app',p['profiles'][0]['secret_refs']['db_app']))
    case('shared_app_migration_secret',lambda p,c:p['profiles'][0]['secret_refs'].__setitem__('db_migration',p['profiles'][0]['secret_refs']['db_app']))
    case('non_placeholder_secret',lambda p,c:p['profiles'][0]['secret_refs'].__setitem__('db_app','not-a-valid-reference'))
    case('missing_secret_purpose',lambda p,c:p['profiles'][0]['secret_refs'].pop('proof_review'))
    case('proof_public_zone_shared',lambda p,c:p['profiles'][0]['storage_zones'].__setitem__('proof',p['profiles'][0]['storage_zones']['public_derivative']))
    case('storage_cross_env',lambda p,c:p['profiles'][1]['storage_zones'].__setitem__('proof',p['profiles'][0]['storage_zones']['proof']))
    case('unexpected_secret_field',lambda p,c:p['profiles'][0].__setitem__('plaintext_credential','invalid-design-value'))
    case('loopback_widened',lambda p,c:p['profiles'][0].__setitem__('public_app_binding','all_interfaces'))
    case('shared_compute',lambda p,c:p['profiles'][1].__setitem__('planned_compute_boundary','shared_prod_daemon'))
    case('cross_route_enabled',lambda p,c:p.__setitem__('no_cross_environment_routes',False))
    case('prod_not_separate',lambda p,c:p.__setitem__('production_outside_development_test_compute',False))
    case('runtime_created_claim',lambda p,c:p.__setitem__('runtime_created',True))
    case('contract_deploy_enabled',lambda p,c:c.__setitem__('deployment_allowed',True))
    return results
