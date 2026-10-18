"""Read-only design-catalog review and isolated row-relationship examples.

This module does not connect to PostgreSQL, parse/execute DDL, or test a live service.
Only the explicitly represented row-check subset is modeled.
"""
import copy,uuid
from datetime import datetime
TYPES={'uuid','text','integer','bigint','timestamptz','boolean','bytea','numeric'}
CHECKS={'positive','nonnegative','at_least','range','enum','exactly_one_nonnull','all_or_none','time_after','less_or_equal','not_equal','not_equal_if_present','required_when','null_when','all_present_when','equal_when','implies_value','typed_target','typed_subject_match','title_by_category','topic_by_category'}
class DesignError(ValueError):pass
def need(ok,message):
    if not ok:raise DesignError(message)
def signature(k):return (k['columns'],k['target'],k['references'])
def required_relationships():
    return {
        'comments':(['post_id','parent_id'],'comments',['post_id','id']),
        'messages':(['conversation_id','sender_participant_id'],'conversation_participants',['conversation_id','id']),
        'verification_evidence':(['file_id','owner_user_id','purpose'],'files',['id','owner_user_id','purpose']),
        'completion_records':(['post_id','response_id'],'responses',['post_id','id']),
        'activity_organizers':(['activity_id','post_id'],'activities',['id','post_id']),
        'activity_applications':(['activity_id','participant_id','applicant_user_id'],'activity_participants',['activity_id','id','user_id']),
        'feedback_replies':(['task_id','feedback_id'],'feedback_tasks',['id','feedback_id']),
    }
def validate_catalog(model):
    tables=model['tables'];by={t['name']:t for t in tables}
    need(len(by)==len(tables),'Duplicate entity')
    need(not model['ddl_executed'],'Design called executed DDL')
    need(not set(by)&set(model['excluded_p2_or_unapproved_tables']),'P2/unapproved entity added')
    for t in tables:
        fields={f['name']:f for f in t['columns']};name=t['name']
        need(len(fields)==len(t['columns']),'Duplicate field: '+name)
        need(t['primary_key'] and all(k in fields and not fields[k]['nullable'] for k in t['primary_key']),'Missing/nullable PK: '+name)
        need(t['data_classes'] and t['source_ids'] and t['retention_ids'],'Source/data/retention mapping absent: '+name)
        for f in fields.values():
            need(f['type'] in TYPES and f['phase']>=t['phase'],'Invalid type/phase: '+name+'.'+f['name'])
            if f['enum'] is not None and f['default'] is not None:need(f['default'] in f['enum'],'Default not in enum: '+name)
        for u in t['uniques']:
            need(set(u['columns'])<=set(fields),'Unique references missing field: '+name)
            if u['predicate']:need(u['predicate']['field'] in fields,'Partial unique predicate references missing field')
        for k in t['foreign_keys']:
            need(k['target'] in by,'FK target missing: '+name)
            target=by[k['target']];parent={f['name']:f for f in target['columns']}
            need(len(k['columns'])==len(k['references'])>0,'FK arity differs: '+name)
            need(set(k['columns'])<=set(fields) and set(k['references'])<=set(parent),'FK field missing: '+name)
            keys=[target['primary_key']]+[u['columns'] for u in target['uniques'] if u['predicate'] is None]
            need(k['references'] in keys,'FK target is not nonpartial candidate key: '+name)
            need(all(fields[c]['type']==parent[p]['type'] for c,p in zip(k['columns'],k['references'])),'FK type differs: '+name)
            need(k['phase']>=target['phase'] and all(fields[c]['phase']<=k['phase'] for c in k['columns']) and all(parent[p]['phase']<=k['phase'] for p in k['references']),'Forward/incomplete phased FK: '+name)
            need(k['on_delete']=='NO ACTION','Unreviewed destructive cascade: '+name)
        for c in t['row_checks']:
            need(c['kind'] in CHECKS and set(c['columns'])<=set(fields),'Unknown/cross-table CHECK: '+name)
            need(c['phase']>=max(fields[x]['phase'] for x in c['columns']),'CHECK introduced before field: '+name)
    for name,sig in required_relationships().items():
        need(name in by and any(signature(k)==sig for k in by[name]['foreign_keys']),'Critical same-scope FK missing: '+name)
    need(any(c['kind']=='exactly_one_nonnull' and c['columns']==['user_id','admin_id'] for c in by['sessions']['row_checks']),'Session subject XOR missing')
    need(any(c['kind']=='typed_subject_match' for c in by['idempotency_operations']['row_checks']),'Idempotency subject mismatch possible')
    need(next(f for f in by['posts']['columns'] if f['name']=='is_anonymous')['default'] is None,'Anonymous choice defaulted')
    need(next(f for f in by['comments']['columns'] if f['name']=='post_id')['nullable'] is False,'Composite FK can escape through NULL post')
    need(next(f for f in by['messages']['columns'] if f['name']=='sender_participant_id')['nullable'] is False,'Composite FK can escape through NULL sender')
    need(any(u['columns']==['conversation_id','sender_participant_id','operation_key'] for u in by['messages']['uniques']),'Cross-transport message idempotency missing')
    need(by['files']['phase']<by['verification_evidence']['phase'] and by['reports']['phase']==by['report_tasks']['phase']==40,'M1 file/M2 governance dependency wrong')
    need('deletion_stream_state' in by and by['deletion_stream_state']['phase']==10,'Committed deletion watermark state missing')
    for name in ['audit_events','security_events','outbox_events']:
        need(not {'body','token','download_url','proof','anonymous_mapping','payload','extra','exception'}&{f['name'] for f in by[name]['columns']},'Sensitive diagnostic payload added: '+name)
    plan=migration_plan(model)
    return {'entities':len(tables),'columns':sum(len(t['columns']) for t in tables),'foreign_keys':sum(len(t['foreign_keys']) for t in tables),'row_checks':sum(len(t['row_checks']) for t in tables),'first_batch_entities':sum(t['phase']<=30 for t in tables),'phases':len(plan['batches'])}

def migration_plan(model):
    by={t['name']:t for t in model['tables']};created=set();batches=[]
    for phase in sorted(map(int,model['phases'])):
        pending={t['name'] for t in by.values() if t['phase']==phase};order=[]
        while pending:
            ready=sorted(n for n in pending if all(k['target']==n or k['target'] in created for k in by[n]['foreign_keys'] if k['phase']<=phase))
            need(ready,'Cyclic/forward table dependency in phase '+str(phase)+': '+','.join(sorted(pending)))
            for n in ready:created.add(n);pending.remove(n);order.append(n)
        extensions=[{'table':t['name'],'columns':[f['name'] for f in t['columns'] if f['phase']==phase]} for t in by.values() if t['phase']<phase and any(f['phase']==phase for f in t['columns'])]
        foreign_extensions=[{'table':t['name'],'foreign_key':k} for t in by.values() for k in t['foreign_keys'] if t['phase']<phase and k['phase']==phase]
        checks=[{'table':t['name'],'constraint_id':c['constraint_id'],'action':'install'} for t in by.values() for c in t['row_checks'] if c['phase']==phase]
        checks +=[{'table':t['name'],'constraint_id':c['constraint_id'],'action':'replace_after_new_guard_installed'} for t in by.values() for c in t['row_checks'] if c.get('until_phase')==phase]
        batches.append({'phase':phase,'label':model['phases'][str(phase)],'create_order':order,'add_columns_before_constraints':extensions,'add_foreign_keys_after_targets_exist':foreign_extensions,'check_changes':checks,'executed':False,'mode':'design_plan_only'})
    return {'base':model['base'],'first_batch_phases':[10,20,30],'batches':batches,'ddl_or_alembic_executed':False,'database_target':None}

def row_check(c,row):
    vals=[row.get(k) for k in c['columns']];kind=c['kind'];present=[v for v in vals if v is not None]
    if kind=='enum':return vals[0] is None or vals[0] in c['values']
    if kind=='positive':return all(v>0 for v in present)
    if kind=='nonnegative':return all(v>=0 for v in present)
    if kind=='at_least':return all(v>=c['value'] for v in present)
    if kind=='range':return all(v>=c.get('minimum',float('-inf')) and v<=c.get('maximum',float('inf')) for v in present)
    if kind=='exactly_one_nonnull':return len(present)==1
    if kind=='all_or_none':return len(present) in {0,len(vals)}
    if kind in {'time_after','less_or_equal','not_equal','not_equal_if_present'}:
        if len(present)!=len(vals):return True
        if kind=='time_after':return vals[0]>vals[1]
        if kind=='less_or_equal':return vals[0]<=vals[1]
        return vals[0]!=vals[1]
    if kind=='required_when':return vals[0]!=c['when'] or all(v is not None for v in vals[1:])
    if kind=='null_when':return vals[0]!=c['when'] or all(v is None for v in vals[1:])
    if kind=='all_present_when':return vals[0] not in c['when'] or all(v is not None for v in vals[1:])
    if kind=='equal_when':return vals[0]!=c['when'] or all(v is not None for v in vals[1:]) and len(set(vals[1:]))==1
    if kind=='implies_value':return vals[0]!=c['when'] or vals[1]==c['then']
    if kind=='typed_target':return vals[0] in c['mapping'] and sum(v is not None for v in vals[1:])==1 and row.get(c['mapping'][vals[0]]) is not None
    if kind=='typed_subject_match':return (vals[0]=='user' and vals[1]==vals[2] and vals[2] is not None and vals[3] is None) or (vals[0]=='admin' and vals[1]==vals[3] and vals[3] is not None and vals[2] is None)
    if kind=='title_by_category':return vals[0]=='campus_life' or isinstance(vals[1],str) and bool(vals[1].strip())
    if kind=='topic_by_category':return vals[0]=='campus_life' or vals[1] is None
    raise DesignError('Unsupported synthetic row rule')

def validate_rows(model,data,phase=80):
    by={t['name']:t for t in model['tables']}
    for name,rows in data.items():
        t=by[name];fields={f['name']:f for f in t['columns'] if f['phase']<=phase}
        for row in rows:
            need(set(row)<=set(fields),'Unexpected model field')
            for f in fields.values():need(f['nullable'] or row.get(f['name']) is not None,'NULL required field: '+name+'.'+f['name'])
            for c in t['row_checks']:
                if c['phase']<=phase and phase<c.get('until_phase',1000):need(row_check(c,row),'Row design violation: '+name+'.'+c['constraint_id'])
        for u in [{'columns':t['primary_key'],'predicate':None,'nulls_distinct':False}]+t['uniques']:
            seen=set()
            for row in rows:
                p=u['predicate']
                if p and row.get(p['field']) not in p['in']:continue
                key=tuple(row.get(c) for c in u['columns'])
                if u['nulls_distinct'] and None in key:continue
                need(key not in seen,'Unique design violation: '+name);seen.add(key)
        for k in t['foreign_keys']:
            if k['phase']>phase:continue
            parent={tuple(r.get(c) for c in k['references']) for r in data.get(k['target'],[])}
            for row in rows:
                key=tuple(row.get(c) for c in k['columns'])
                if None in key:
                    need(k['match']=='SIMPLE' or all(v is None for v in key),'Partial NULL composite FK: '+name)
                    continue
                need(key in parent,'Same-scope FK model violation: '+name+' -> '+k['target'])
    return True

def identifier(label):return str(uuid.uuid5(uuid.NAMESPACE_URL,'synthetic-only:'+label))
def sample_row(model,name,key,**overrides):
    t=next(t for t in model['tables'] if t['name']==name);row={}
    for f in t['columns']:
        n=f['name'];default=f['default']
        if n in overrides:row[n]=overrides[n]
        elif default in {'server_now','server_maintained'}:row[n]='2026-10-18T00:00:00Z'
        elif default is not None:row[n]=default
        elif f['nullable']:row[n]=None
        elif f['enum']:row[n]=f['enum'][0]
        elif f['type']=='uuid':row[n]=identifier(key+':'+n)
        elif f['type'] in {'integer','bigint','numeric'}:row[n]=1
        elif f['type']=='boolean':row[n]=False
        elif f['type']=='timestamptz':row[n]='2026-10-19T00:00:00Z'
        else:row[n]='synthetic-placeholder'
    row.update(overrides);return row

def execute_probes(model):
    results=[]
    def ok(name,value):results.append({'name':name,'passed':bool(value),'method':'synthetic_catalog_or_relation_model_not_PostgreSQL'})
    def rejects(name,fn):
        try:fn();value=False
        except DesignError:value=True
        ok(name,value)
    validate_catalog(model);ok('original_catalog_valid',True)
    for name,child in [('cross_post_fk_missing','comments'),('cross_conversation_fk_missing','messages'),('proof_file_owner_fk_missing','verification_evidence'),('application_owner_fk_missing','activity_applications'),('organizer_post_fk_missing','activity_organizers'),('feedback_task_scope_fk_missing','feedback_replies')]:
        changed=copy.deepcopy(model);t=next(t for t in changed['tables'] if t['name']==child);sig=required_relationships()[child]
        t['foreign_keys']=[k for k in t['foreign_keys'] if signature(k)!=sig]
        rejects('reject_'+name,lambda m=changed:validate_catalog(m))
    changed=copy.deepcopy(model);t=next(t for t in changed['tables'] if t['name']=='sessions');t['row_checks']=[c for c in t['row_checks'] if c['kind']!='exactly_one_nonnull'];rejects('reject_missing_session_xor',lambda:validate_catalog(changed))
    for table_name,column_name in [('comments','post_id'),('messages','sender_participant_id')]:
        changed=copy.deepcopy(model);t=next(t for t in changed['tables'] if t['name']==table_name);next(c for c in t['columns'] if c['name']==column_name)['nullable']=True
        rejects('reject_nullable_scope_'+table_name,lambda m=changed:validate_catalog(m))
    changed=copy.deepcopy(model);changed['tables'].append(dict(copy.deepcopy(changed['tables'][0]),name='comment_mentions'));rejects('reject_P2_table',lambda:validate_catalog(changed))
    changed=copy.deepcopy(model);t=next(t for t in changed['tables'] if t['name']=='files');t['phase']=40;rejects('reject_files_deferred_past_verification',lambda:validate_catalog(changed))
    changed=copy.deepcopy(model);t=next(t for t in changed['tables'] if t['name']=='audit_events');t['columns'].append({'name':'body','type':'text','nullable':True,'default':None,'meaning':'synthetic','visibility':'control_only','enum':None,'phase':10,'gate':None});rejects('reject_audit_body',lambda:validate_catalog(changed))
    changed=copy.deepcopy(model);t=next(t for t in changed['tables'] if t['name']=='comments');next(u for u in t['uniques'] if u['columns']==['post_id','id'])['predicate']={'field':'moderation_state','in':['approved']};rejects('reject_partial_unique_as_fk_target',lambda:validate_catalog(changed))
    changed=copy.deepcopy(model);t=next(t for t in changed['tables'] if t['name']=='posts');next(f for f in t['columns'] if f['name']=='is_anonymous')['default']=False;rejects('reject_implicit_anonymity_choice',lambda:validate_catalog(changed))

    data={}
    def add(name,label,**kwargs):
        row=sample_row(model,name,label,**kwargs);data.setdefault(name,[]).append(row);return row
    u1=add('users','u1',id=identifier('u1'));u2=add('users','u2',id=identifier('u2'));u3=add('users','u3',id=identifier('u3'))
    admin=add('admin_accounts','a1',id=identifier('a1'))
    add('categories','errand',code='errand');add('categories','partner',code='partner')
    p1=add('posts','post1',id=identifier('p1'),category_code='errand',title='Synthetic one',is_anonymous=True)
    p2=add('posts','post2',id=identifier('p2'),category_code='errand',title='Synthetic two',is_anonymous=False)
    p3=add('posts','post3',id=identifier('p3'),category_code='partner',title='Synthetic activity',is_anonymous=False)
    add('post_owners','po1',post_id=p3['id'],user_id=u1['id']);add('post_owners','po2',post_id=p2['id'],user_id=u1['id'])
    comment=add('comments','c1',id=identifier('c1'),post_id=p1['id'],parent_id=None)
    add('comments','c2',id=identifier('c2'),post_id=p1['id'],parent_id=comment['id'])
    cv1=add('conversations','cv1',id=identifier('cv1'),context_kind='real',post_id=None)
    cv2=add('conversations','cv2',id=identifier('cv2'),context_kind='real',post_id=None)
    cp1=add('conversation_participants','cp1',id=identifier('cp1'),conversation_id=cv1['id'],display_ref=identifier('display1'))
    cp2=add('conversation_participants','cp2',id=identifier('cp2'),conversation_id=cv1['id'],display_ref=identifier('display2'))
    cp3=add('conversation_participants','cp3',id=identifier('cp3'),conversation_id=cv2['id'],display_ref=identifier('display3'))
    for i,c,p,u in [(1,cv1,cp1,u1),(2,cv1,cp2,u2),(3,cv2,cp3,u3)]:add('conversation_participant_accounts','map'+str(i),conversation_id=c['id'],participant_id=p['id'],user_id=u['id'])
    msg=add('messages','m1',id=identifier('m1'),conversation_id=cv1['id'],sender_participant_id=cp1['id'],sequence=1,operation_key='synthetic-msg-key',kind='text',body='Synthetic text')
    add('sessions','session',user_id=u1['id'],admin_id=None,expires_at='2026-11-18T00:00:00Z')
    up1=add('file_uploads','up1',id=identifier('up1'),owner_user_id=u1['id'],context_kind='self_verification',purpose='verification')
    up2=add('file_uploads','up2',id=identifier('up2'),owner_user_id=u1['id'],context_kind='new_post',purpose='public_image')
    up3=add('file_uploads','up3',id=identifier('up3'),owner_user_id=u1['id'],context_kind='self_verification',purpose='verification')
    f1=add('files','f1',id=identifier('f1'),upload_id=up1['id'],owner_user_id=u1['id'],purpose='verification',state='ready',received_size_bytes=128,detected_mime='image/png',content_fingerprint='synthetic-fingerprint')
    f2=add('files','f2',id=identifier('f2'),upload_id=up2['id'],owner_user_id=u1['id'],purpose='public_image',state='ready',received_size_bytes=128,detected_mime='image/png',content_fingerprint='synthetic-fingerprint2')
    add('files','f3',id=identifier('f3'),upload_id=up3['id'],owner_user_id=u1['id'],purpose='verification',state='quarantined',received_size_bytes=None,content_fingerprint=None,detected_mime=None)
    vr=add('verification_requests','vr1',id=identifier('vr1'),user_id=u1['id'])
    add('verification_evidence','ve1',request_id=vr['id'],owner_user_id=u1['id'],file_id=f1['id'],purpose='verification')
    response=add('responses','rsp',id=identifier('rsp'),post_id=p1['id'],responder_user_id=u2['id'],state='confirmed')
    completion=add('completion_records','cmpl',id=identifier('cmpl'),post_id=p1['id'],response_id=response['id'])
    party1=add('completion_parties','pty1',completion_id=completion['id'],party_ref=identifier('pty1'),user_id=u1['id'],role='requester')
    party2=add('completion_parties','pty2',completion_id=completion['id'],party_ref=identifier('pty2'),user_id=u2['id'],role='responder')
    for p in [party1,party2]:add('completion_confirmations',p['party_ref'],completion_id=completion['id'],party_ref=p['party_ref'])
    review=add('reviews','rv1',completion_id=completion['id'],reviewer_party_ref=party1['party_ref'],reviewee_party_ref=party2['party_ref'],stars=5)
    add('post_partner_details','pd',post_id=p3['id'],category_code='partner',subtype='activity')
    activity=add('activities','act',id=identifier('act'),post_id=p3['id'],subtype='activity',total_capacity=3,occupied_people=2,admission='review')
    add('activity_organizers','org',activity_id=activity['id'],post_id=p3['id'],user_id=u1['id'])
    add('activity_participants','orgpart',id=identifier('orgpart'),activity_id=activity['id'],user_id=u1['id'],role='organizer')
    participant=add('activity_participants','member',id=identifier('member'),activity_id=activity['id'],user_id=u2['id'],role='applicant')
    add('activity_applications','app',activity_id=activity['id'],applicant_user_id=u2['id'],participant_id=participant['id'],state='confirmed')
    fb=add('feedback','fb',id=identifier('fb'),user_id=u1['id']);fb2=add('feedback','fb2',id=identifier('fb2'),user_id=u2['id'])
    task=add('feedback_tasks','ft',id=identifier('ft'),feedback_id=fb['id'],assigned_admin_id=admin['id'])
    add('feedback_replies','fr',feedback_id=fb['id'],task_id=task['id'],author_admin_id=admin['id'])
    add('idempotency_operations','idem',user_id=u1['id'],admin_id=None,subject_kind='user',subject_ref=u1['id'],operation_key='synthetic-op',expires_at='2026-11-18T00:00:00Z')
    ok('consistent_model_rows_with_metadata_only_file',validate_rows(model,data))
    def changed_row(name,index,values):
        d=copy.deepcopy(data);d[name][index].update(values);return d
    invalid=[('cross_post_reply','comments',1,{'post_id':p2['id']}),('cross_conversation_sender','messages',0,{'sender_participant_id':cp3['id']}),('null_sender_bypass','messages',0,{'sender_participant_id':None}),('null_post_scope','comments',1,{'post_id':None}),('session_two_subjects','sessions',0,{'admin_id':admin['id']}),('session_no_subject','sessions',0,{'user_id':None}),('proof_other_owner','verification_evidence',0,{'owner_user_id':u2['id']}),('proof_public_file','verification_evidence',0,{'file_id':f2['id']}),('unreceived_file_ready','files',2,{'state':'ready'}),('negative_file_size','files',0,{'received_size_bytes':-1}),('review_zero_stars','reviews',0,{'stars':0}),('review_six_stars','reviews',0,{'stars':6}),('self_review','reviews',0,{'reviewee_party_ref':party1['party_ref']}),('same_real_completion_parties','completion_parties',1,{'user_id':u1['id']}),('linked_party_without_account','completion_parties',0,{'user_id':None}),('unlinked_party_keeps_account','completion_parties',0,{'link_state':'unlinked'}),('other_post_completion','completion_records',0,{'post_id':p2['id']}),('over_capacity','activities',0,{'occupied_people':4}),('zero_capacity','activities',0,{'total_capacity':0}),('other_post_organizer','activity_organizers',0,{'post_id':p2['id']}),('other_user_application_member','activity_applications',0,{'applicant_user_id':u3['id']}),('confirmed_without_participant','activity_applications',0,{'participant_id':None}),('other_feedback_task_reply','feedback_replies',0,{'feedback_id':fb2['id']}),('idempotency_subject_spoof','idempotency_operations',0,{'subject_ref':u2['id']}),('missing_title_six_classes','posts',0,{'title':None}),('topic_outside_campus_life','posts',0,{'topic':'校园日常'}),('expired_session_at_creation','sessions',0,{'expires_at':'2026-10-17T00:00:00Z'})]
    for name,t,i,values in invalid:rejects('reject_'+name,lambda t=t,i=i,v=values:validate_rows(model,changed_row(t,i,v)))
    extra=[('processed_verification_missing_reviewer','verification_requests',0,{'state':'approved'}),('approved_old_post_version','posts',0,{'moderation_state':'approved','reviewed_version':0}),('approved_comment_without_version','comments',0,{'moderation_state':'approved','reviewed_version':None}),('pending_application_points_to_member','activity_applications',0,{'state':'pending'}),('expired_idempotency_at_creation','idempotency_operations',0,{'expires_at':'2026-10-17T00:00:00Z'})]
    for name,t,i,values in extra:rejects('reject_'+name,lambda t=t,i=i,v=values:validate_rows(model,changed_row(t,i,v)))
    for name,t,updates in [('duplicate_message_key','messages',{'id':identifier('m2'),'sequence':2}),('duplicate_message_sequence','messages',{'id':identifier('m2'),'operation_key':'other-key'}),('duplicate_effective_review','reviews',{'id':identifier('rv2')}),('duplicate_confirmation','completion_confirmations',{}),('duplicate_active_application','activity_applications',{'id':identifier('app2')})]:
        d=copy.deepcopy(data);row=copy.deepcopy(d[t][0]);row.update(updates);d[t].append(row);rejects('reject_'+name,lambda d=d:validate_rows(model,d))
    # Active unique means a pending dispute is still effective; invalidation is separate.
    d=changed_row('reviews',0,{'dispute_state':'pending'});ok('dispute_does_not_erase_effectiveness',validate_rows(model,d) and d['reviews'][0]['validity']=='effective')
    d=copy.deepcopy(data);d['completion_confirmations']=[];d['reviews']=[];d['completion_parties'][0].update(user_id=None,link_state='unlinked');ok('policy_unlink_without_new_eligibility',validate_rows(model,d))
    plan=migration_plan(model);ok('first_batch_has_files_before_proof',next(i for i,b in enumerate(plan['batches']) if 'files' in b['create_order'])<next(i for i,b in enumerate(plan['batches']) if 'verification_evidence' in b['create_order']))
    ok('m3_extends_m2_target_columns_after_targets_exist',any(e['table']=='reports' and set(e['columns'])=={'comment_id','conversation_id','message_id'} for b in plan['batches'] if b['phase']==50 for e in b['add_columns_before_constraints']))
    # Atomic capacity algebra, including both orders. This is not a DB concurrency test.
    import itertools
    def allocate(s,key):
        if key in s['allocated']:return 'existing'
        if s['occupied']+1>s['total']:return 'full'
        s['allocated'][key]=1;s['occupied']+=1;return 'confirmed'
    for order in itertools.permutations(['syn-a','syn-b']):
        s={'occupied':2,'total':3,'allocated':{}};out=[allocate(s,k) for k in order]
        ok('capacity_atomic_order_'+'_'.join(order),out.count('confirmed')==1 and out.count('full')==1 and s['occupied']==3)
        accepted=next(iter(s['allocated']));before=s['occupied'];allocate(s,accepted);ok('duplicate_join_no_double_count_'+'_'.join(order),s['occupied']==before)
        for attempt in range(2):
            seats=s['allocated'].pop(accepted,0);s['occupied']-=seats
        ok('duplicate_cancel_release_once_'+'_'.join(order),s['occupied']==2)
    d=copy.deepcopy(data);before=d['activities'][0]['occupied_people'];d['activity_applications'].append(sample_row(model,'activity_applications','pending-third',activity_id=activity['id'],applicant_user_id=u3['id'],participant_id=None,state='pending'))
    ok('pending_review_needs_no_member_or_counter_allocation',validate_rows(model,d) and d['activities'][0]['occupied_people']==before)
    return results
