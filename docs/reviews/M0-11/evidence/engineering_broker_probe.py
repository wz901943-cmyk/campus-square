import os,sys,json,socket
from celery import Celery
import redis
app=Celery('m011_engineering_probe',broker=os.environ['CELERY_BROKER_URL'],backend=os.environ['CELERY_RESULT_BACKEND'])
app.conf.update(task_serializer='json',result_serializer='json',accept_content=['json'],task_always_eager=False,broker_connection_retry_on_startup=False,result_expires=60,worker_prefetch_multiplier=1)
@app.task(name='m011.synthetic.echo')
def echo(value):
    assert value=={'kind':'synthetic','value':7}
    return {'kind':'synthetic','value':8}
if __name__=='__main__':
    if sys.argv[1]=='worker':
        app.worker_main(['worker','--loglevel=WARNING','--pool=prefork','--concurrency=1','--without-gossip','--without-mingle','--without-heartbeat'])
    elif sys.argv[1]=='client':
        assert redis.Redis.from_url(os.environ['CELERY_BROKER_URL']).ping()
        task=echo.delay({'kind':'synthetic','value':7});result=task.get(timeout=30)
        assert result=={'kind':'synthetic','value':8}
        print(json.dumps({'broker_ping':True,'real_non_eager_delivery':True,'pool':'prefork','synthetic_result':result}))
    elif sys.argv[1]=='cross':
        own,other=sys.argv[2:4]
        with socket.create_connection((own,6379),timeout=2):pass
        try:
            with socket.create_connection((other,6379),timeout=2):pass
        except OSError:
            print(json.dumps({'own_target_reachable':True,'other_target_reachable':False}))
        else:raise AssertionError('Cross-target network isolation failed')
