"""Static audit of a test design, never a product test runner or a migration."""
import copy

def need(ok,message):
    if not ok:raise ValueError(message)

REQUIRED_EDGES={
 'M1-VERIFY':{'M1-FILE-BASE','M1-DATA-BASE','M1-ADMIN','M1-PRIVACY'},
 'M1-FILE-BASE':{'M1-DATA-BASE'},'M2-POST':{'M2-MOD-BASE'},'M2-MOD-BASE':{'M1-FILE-BASE'},
 'M2-REPORT':{'M2-POST'},'M3-REPORT':{'M2-REPORT'},'M3-FILES':{'M1-FILE-BASE'},
 'M3-RELIABLE':{'M3-FILES'},'M2-SHARE':{'M2-POST'},'M4-REVIEW':{'M4-COMPLETION'},
 'M6-FEEDBACK-OPS':{'M4-FEEDBACK'},'M5-DATA':{'M1-DATA-BASE'},
 'M0-15':{f'M0-{i:02}' for i in range(1,15)}}

def graph_order(graph):
    nodes=graph['nodes'];by={n['id']:n for n in nodes};need(len(nodes)==len(by),'Duplicate task ID')
    for n in nodes:
        need(len(n['depends_on'])==len(set(n['depends_on'])),'Duplicate prerequisite')
        need(set(n['depends_on'])<=set(by),'Unknown prerequisite')
    order=[];remaining=set(by)
    while remaining:
        ready=sorted(n for n in remaining if set(by[n]['depends_on'])<=set(order))
        need(bool(ready),'Dependency cycle')
        order.extend(ready);remaining-=set(ready)
    for name,deps in REQUIRED_EDGES.items():need(name in by and deps<=set(by[name]['depends_on']),'Missing safety/approved-stage prerequisite: '+name)
    need(not graph['runtime_or_stage_start_authorized'] and not graph['original_backlog_modified'],'Graph authorized work or rewrote history')
    for n in nodes:
        need(n['actual_issue'] is None and n['actual_implementation_PR'] is None and n['assigned_person'] is None and n['approval_record'] is None,'Fabricated implementation/person/approval')
        if n['kind']=='stage_gate':need(n['status']=='not_reviewed','Stage gate self-approved')
    return order

def effective_model_catalog(model,corrections):
    effective=copy.deepcopy(model);by={t['name']:t for t in effective['tables']}
    overrides=corrections['table_phase_overrides'];need(len(overrides)==1,'Unexpected model changes')
    x=overrides[0];need((x['table'],x['from_phase'],x['to_phase'])==('responses',60,40),'Wrong response dependency correction')
    t=by['responses'];need(t['phase']==60 and len(t['columns'])==10,'Original response model drift')
    t['phase']=40;t['milestone']=x['effective_milestone']
    for kind in ['columns','foreign_keys','row_checks','indexes']:
        for item in t[kind]:
            if item.get('phase')==60:item['phase']=40
    need(not corrections['original_catalog_and_evidence_modified'] and not corrections['actual_DDL_or_migration_run'] and not corrections['original_business_stage_promises_changed'],'Correction changes frozen source or runs DDL')
    need(x['fields_added']==x['fields_removed']==0 and not x['constraint_semantics_changed'],'Response fields/semantics changed')
    need(sum(v['phase']<=30 for v in by.values())==27,'First 27 batch expanded')
    for v in by.values():
        for fk in v['foreign_keys']:
            need(fk['target'] in by,'Missing target table')
            target=by[fk['target']];phase=fk['phase']
            need(v['phase']<=phase and target['phase']<=phase,'Forward table dependency')
            own={c['name']:c for c in v['columns']};other={c['name']:c for c in target['columns']}
            need(all(own[c]['phase']<=phase for c in fk['columns']) and all(other[c]['phase']<=phase for c in fk['references']),'Forward column dependency')
    return effective

def audit(graph,catalog,matrix,metrics,model,corrections):
    order=graph_order(graph);case_list=catalog['cases'];by={c['id']:c for c in case_list};tasks={n['id'] for n in graph['nodes']}
    need(len(case_list)==len(by),'Duplicate case ID')
    need(set(c['layer'] for c in case_list)=={'unit','interface','database','component','end_to_end','regression'},'Missing layer')
    required_cases={'UT-AUTH':'unit','UT-PM-31':'unit','UT-PM-32':'unit','UI-ANON':'component','REG-MALWARE':'regression','DB-STALE-REVIEW':'database','DB-MSG-COMMIT':'database','DB-LAST-SEAT':'database','DB-RESTORE':'database','DB-REVIEW-UNIQUE':'database','E2E-SHARE':'end_to_end','UI-MESSAGE-IMAGE':'component'}
    need(all(cid in by and by[cid]['layer']==layer for cid,layer in required_cases.items()),'Missing required concrete risk case or wrong test layer')
    need(catalog['actual_business_test_execution_count']==catalog['actual_evidence_files_created']==0,'Static audit pretends to run business tests')
    for c in case_list:
        need(c['task_ids'] and set(c['task_ids'])<=tasks,'Unknown case task')
        need(c['execution_status']=='not_run' and c['actual_result'] is None and c['executed_at'] is None and c['executor'] is None and not c['actual_evidence'],'Fabricated business test outcome')
        need(c['steps'] and c['expected'] and c['fixture_ids'] and c['source_ids'],'Incomplete executable design')
        need(c['evidence_plan'] and all(not e['exists'] and e['path'].startswith('future_runs/<run-id>/'+c['id']+'/') and '..' not in e['path'] for e in c['evidence_plan']),'Planned evidence confused with real file')
    for r in matrix['requirements']:
        ids=set(r['case_ids']);need(ids<=set(by),'Unknown requirement case')
        if r['original_priority']=='P2':need(not ids and not r['task_ids'],'P2 implementation included')
        else:need(ids and r['task_ids'],'Missing P0/P1 requirement route')
        for cid in ids:need(r['requirement_id'] in by[cid]['requirement_ids'],'REQ reverse link mismatch')
        need({x['layer'] for x in r['layer_applicability']}==set(catalog['layers']),'Six-layer applicability missing')
        for x in r['layer_applicability']:
            need(x['reason'] and set(x['case_ids'])=={c for c in ids if by[c]['layer']==x['layer']},'Layer applicability mismatch')
    for m in metrics['metrics']:
        need(m['owner_approval']=='pending_owner_or_contract_confirmation' and m['approved_value'] is None and m['approved_by'] is None and m['approval_evidence'] is None and m['measurement']=='not_run','Threshold self-approved or measured')
        need(m['definition'] and m['population'] and m['unit'],'Metric denominator missing')
    effective=effective_model_catalog(model,corrections)
    response_case=by['DB-TABLE-responses'];need(response_case['original_model_phase']==60 and response_case['effective_dependency_phase']==40 and response_case['task_ids']==['M2-RESPONSE'],'Response test postponed to M4')
    need(by['DB-TABLE-backup_copies']['task_ids']==by['DB-TABLE-restore_runs']['task_ids']==['M5-DATA'],'M5 backup model test moved to M4')
    return dict(task_nodes=len(order),edges=sum(len(n['depends_on']) for n in graph['nodes']),planned_business_cases=len(case_list),all_business_cases_not_run=True,six_layers=6,requirements=len(matrix['requirements']),first_batch_models=27,effective_response_phase=40,actual_migrations_or_business_tests=0)

def execute_probes(graph,catalog,matrix,metrics,model,corrections):
    results=[]
    def run(name,mutator=None):
        vals=copy.deepcopy([graph,catalog,matrix,metrics,model,corrections])
        if mutator:mutator(*vals)
        try:audit(*vals);rejected=False
        except (ValueError,KeyError,TypeError):rejected=True
        results.append(dict(name=name,expected='rejected' if mutator else 'accepted',actual='rejected' if rejected else 'accepted',passed=rejected==bool(mutator),method='static_plan_integrity_audit_not_product_test'))
    def node(g,n):return next(x for x in g['nodes'] if x['id']==n)
    run('valid_source_bound_design')
    run('cycle',lambda g,c,r,m,db,d:node(g,'M0-00')['depends_on'].append('M1-VERIFY'))
    run('unknown_prerequisite',lambda g,c,r,m,db,d:node(g,'M1-VERIFY')['depends_on'].append('UNKNOWN'))
    for task,dep in [('M1-VERIFY','M1-FILE-BASE'),('M1-VERIFY','M1-DATA-BASE'),('M2-POST','M2-MOD-BASE'),('M3-REPORT','M2-REPORT'),('M3-RELIABLE','M3-FILES'),('M4-REVIEW','M4-COMPLETION'),('M6-FEEDBACK-OPS','M4-FEEDBACK')]:
        run('missing_'+task+'_'+dep,lambda g,c,r,m,db,d,t=task,p=dep:node(g,t)['depends_on'].remove(p))
    run('business_pass_without_run',lambda g,c,r,m,db,d:c['cases'][0].__setitem__('execution_status','passed'))
    run('fake_actual_result',lambda g,c,r,m,db,d:c['cases'][0].__setitem__('actual_result','passed'))
    run('fake_evidence_exists',lambda g,c,r,m,db,d:c['cases'][0]['evidence_plan'][0].__setitem__('exists',True))
    run('missing_expected',lambda g,c,r,m,db,d:c['cases'][0].__setitem__('expected',[]))
    run('missing_real_DB_contention_plan',lambda g,c,r,m,db,d:c.__setitem__('cases',[x for x in c['cases'] if x['id']!='DB-LAST-SEAT']))
    run('missing_requirement_route',lambda g,c,r,m,db,d:r['requirements'][0].__setitem__('case_ids',[]))
    run('P2_in_first_release',lambda g,c,r,m,db,d:next(x for x in r['requirements'] if x['original_priority']=='P2').__setitem__('case_ids',[c['cases'][0]['id']]))
    run('threshold_self_approved',lambda g,c,r,m,db,d:m['metrics'][0].__setitem__('approved_value',500))
    run('stage_self_approved',lambda g,c,r,m,db,d:node(g,'M0-15').__setitem__('status','accepted'))
    run('fake_issue',lambda g,c,r,m,db,d:node(g,'M1-VERIFY').__setitem__('actual_issue','invented'))
    run('responses_still_M4',lambda g,c,r,m,db,d:d['table_phase_overrides'][0].__setitem__('to_phase',60))
    run('DDL_claim',lambda g,c,r,m,db,d:d.__setitem__('actual_DDL_or_migration_run',True))
    run('expanded_response_fields',lambda g,c,r,m,db,d:d['table_phase_overrides'][0].__setitem__('fields_added',1))
    return results
