"""Isolated synthetic design probes; this is not a production policy engine.

No network, files, actual personal data, storage, authentication or database operations.
"""
from datetime import datetime,timezone
import calendar,copy

def file_access(x):
    required={'actor','file','capability','now'}
    if set(x)!=required:return False
    a,f,c=x['actor'],x['file'],x['capability']
    if not (a.get('active') and a.get('authorized') and a.get('scope')==f.get('scope')):return False
    if f.get('state')!='ready' or f.get('deleted') or f.get('purpose')!=c.get('purpose'):return False
    if not (f.get('scan_passed') and f.get('moderation_passed') and f.get('metadata_removed')):return False
    if not (f.get('scan_fingerprint')==f.get('fingerprint')==f.get('moderation_fingerprint')):return False
    if not (c.get('actor')==a.get('id') and c.get('file')==f.get('id') and c.get('action')=='read'):return False
    if not (c.get('permission_epoch')==a.get('permission_epoch')==f.get('permission_epoch')):return False
    if c.get('kind')!='online_session_bound' or not c.get('online_recheck'):return False
    if c.get('expires_at',0)<=x['now']:return False
    if f.get('purpose')=='verification' and not (a.get('assigned_task') and a.get('mfa') and a.get('fresh_verification')):return False
    return True

LOG_FIELDS={'event_kind','time','request_ref','route_template','result_kind','duration_bucket'}
AUDIT_FIELDS={'actor_ref','task_ref','resource_ref','reason_kind','approval_ref','review_ref','action','time','result_kind'}
def valid_record(record,audit=False):
    import re
    if not set(record)<=(AUDIT_FIELDS if audit else LOG_FIELDS):return False
    for k,v in record.items():
        if not isinstance(v,str) or not v:return False
        if k.endswith('_ref') and re.fullmatch(r'syn-[a-z0-9-]+',v) is None:return False
        if k=='time':
            if v!='2026-10-18T00:00:00Z':return False
        elif k=='route_template':
            if v not in {'/api/v1/posts/{post_ref}','/api/v1/files/{file_ref}/access'}:return False
        elif not k.endswith('_ref') and v not in {'file_access','permission_denied','denied','allowed','under_100ms','case_review','read'}:return False
    return True

def replay(snapshot,events,start_seq,target_seq):
    """A narrow deletion-ledger model; no database restoration is performed."""
    if target_seq<start_seq:raise ValueError('Unknown or older ledger watermark')
    unique={}
    for e in events:
        if set(e)!={'seq','resource_ref'} or not isinstance(e['seq'],int):raise ValueError('Bad event')
        if e['seq'] in unique and unique[e['seq']]!=e:raise ValueError('Conflicting event identity')
        unique[e['seq']]=e
    seqs=sorted(unique)
    if seqs!=list(range(start_seq+1,target_seq+1)):raise ValueError('Incomplete deletion ledger')
    result=copy.deepcopy(snapshot)
    for seq in seqs:result.pop(unique[seq]['resource_ref'],None)
    return result

def backup_allowed(original_birth,copied_at,now,retention_days=30):
    return original_birth<=copied_at<=now and now-original_birth<retention_days*86400

def add_calendar_months(stamp,months):
    year=stamp.year+(stamp.month-1+months)//12
    month=(stamp.month-1+months)%12+1
    return stamp.replace(year=year,month=month,day=min(stamp.day,calendar.monthrange(year,month)[1]))

def execute():
    results=[]
    def record(name,ok):
        results.append({'name':name,'passed':bool(ok),'method':'synthetic_design_model_not_service_test'})
    good={'actor':{'id':'syn-a','active':True,'authorized':True,'scope':'syn-c1','permission_epoch':3,'assigned_task':True,'mfa':True,'fresh_verification':True},'file':{'id':'syn-f','state':'ready','deleted':False,'scope':'syn-c1','purpose':'conversation','permission_epoch':3,'scan_passed':True,'moderation_passed':True,'metadata_removed':True,'fingerprint':'synthetic-fp','scan_fingerprint':'synthetic-fp','moderation_fingerprint':'synthetic-fp'},'capability':{'actor':'syn-a','file':'syn-f','purpose':'conversation','action':'read','permission_epoch':3,'kind':'online_session_bound','online_recheck':True,'expires_at':200},'now':100}
    record('valid_current_session_file_design',file_access(good))
    negatives=[('revoked_actor','actor','active',False),('nonmember','actor','authorized',False),('cross_conversation','actor','scope','syn-c2'),('quarantine','file','state','quarantined'),('deleted','file','deleted',True),('scan_failure','file','scan_passed',False),('moderation_unavailable','file','moderation_passed',False),('gps_not_removed','file','metadata_removed',False),('stale_scan','file','scan_fingerprint','old'),('stale_moderation','file','moderation_fingerprint','old'),('forwarded_capability','capability','actor','syn-other'),('other_file','capability','file','syn-other'),('wrong_action','capability','action','write'),('wrong_purpose','capability','purpose','verification'),('old_permission_epoch','capability','permission_epoch',2),('new_actor_epoch','actor','permission_epoch',4),('signed_url_only','capability','kind','presigned_get'),('no_online_recheck','capability','online_recheck',False),('expiry_boundary','capability','expires_at',100)]
    for title,section,key,value in negatives:
        x=copy.deepcopy(good);x[section][key]=value;record('reject_'+title,not file_access(x))
    proof=copy.deepcopy(good);proof['file']['purpose']=proof['capability']['purpose']='verification'
    record('proof_with_current_task_mfa_design',file_access(proof))
    for k in ['assigned_task','mfa','fresh_verification']:
        x=copy.deepcopy(proof);x['actor'][k]=False;record('reject_proof_without_'+k,not file_access(x))
    log={'event_kind':'file_access','time':'2026-10-18T00:00:00Z','request_ref':'syn-r','route_template':'/api/v1/files/{file_ref}/access','result_kind':'denied','duration_bucket':'under_100ms'}
    audit={'actor_ref':'syn-admin','task_ref':'syn-case','resource_ref':'syn-f','reason_kind':'case_review','approval_ref':'syn-approval','review_ref':'syn-review','action':'read','time':'2026-10-18T00:00:00Z','result_kind':'denied'}
    record('minimal_log_allowed',valid_record(log));record('minimal_audit_allowed',valid_record(audit,True))
    for field in ['body','proof','access_token','download_url','anonymous_user_mapping','exception','extra','ocr_text']:
        for audit_flag,original in [(False,log),(True,audit)]:
            x=dict(original);x[field]={'payload':'synthetic-sensitive-placeholder'}
            record(('audit_' if audit_flag else 'log_')+'reject_'+field,not valid_record(x,audit_flag))
    for field,value in [('route_template','/api/v1/files/syn-f/access?token=synthetic'),('result_kind','synthetic private body'),('request_ref','https://synthetic.invalid/private')]:
        x=dict(log);x[field]=value;record('reject_free_value_'+field,not valid_record(x))
    snapshot={'syn-deleted':{'public':'synthetic text'},'syn-kept':{'public':'synthetic text'}}
    events=[{'seq':1,'resource_ref':'syn-deleted'},{'seq':2,'resource_ref':'syn-absent'}]
    expected={'syn-kept':{'public':'synthetic text'}}
    record('restore_suppresses_deleted_resource',replay(snapshot,events,0,2)==expected)
    record('duplicate_replay_idempotent',replay(replay(snapshot,events,0,2),events*2,0,2)==expected)
    record('out_of_order_replay_same_result',replay(snapshot,list(reversed(events)),0,2)==expected)
    for title,ev,target in [('gap',[events[1]],2),('stale_watermark',events,3),('missing_ledger',[],2),('conflicting_event',[events[0],{'seq':1,'resource_ref':'syn-kept'}],1)]:
        try:replay(snapshot,ev,0,target);ok=False
        except ValueError:ok=True
        record('block_restore_'+title,ok)
    record('new_backup_recoverable_within_window',backup_allowed(0,0,29*86400))
    record('copied_backup_does_not_reset_age',not backup_allowed(0,29*86400,31*86400))
    record('expiry_exact_boundary_not_recoverable',not backup_allowed(0,0,30*86400))
    record('invalid_future_birth_rejected',not backup_allowed(100,50,200))
    record('six_calendar_months_not_180_days',add_calendar_months(datetime(2026,3,1,tzinfo=timezone.utc),6)==datetime(2026,9,1,tzinfo=timezone.utc))
    record('month_end_calendar_safe',add_calendar_months(datetime(2026,8,31,tzinfo=timezone.utc),6)==datetime(2027,2,28,tzinfo=timezone.utc))
    return results
