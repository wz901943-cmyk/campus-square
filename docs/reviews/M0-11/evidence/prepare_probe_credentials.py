from pathlib import Path
import secrets,json
T=Path('D:/suyin/m0-11-tools-20261018');P=T/'runtime-private';P.mkdir(exist_ok=True)
for role in ['dev','test']:
 password=secrets.token_urlsafe(32)
 (P/(role+'.redis.conf')).write_text('bind 0.0.0.0\nport 6379\nprotected-mode yes\nsave ""\nappendonly no\nrequirepass '+password+'\n',encoding='utf8')
 url='redis://:'+password+'@m011-'+role+'-redis:6379/0'
 (P/(role+'.env')).write_text('CELERY_BROKER_URL='+url+'\nCELERY_RESULT_BACKEND='+url+'\n',encoding='utf8')
print('Ephemeral per-target credentials generated locally; values not logged or committed')
