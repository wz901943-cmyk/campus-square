from pathlib import Path
import urllib.request,json,hashlib,gzip,tarfile,io,concurrent.futures
T=Path('D:/suyin/m0-11-tools-20261018');A=T/'linux-artifacts';A.mkdir(exist_ok=True)
def req(url,headers=None):
 with urllib.request.urlopen(urllib.request.Request(url,headers=headers or {}),timeout=90) as r:return r.read()
def checked(url,path,digest=None,headers=None):
 if not path.exists():path.write_bytes(req(url,headers))
 b=path.read_bytes();sha=hashlib.sha256(b).hexdigest()
 if digest:assert sha==digest.split(':')[-1],url
 return b,sha

def image(repo,tag):
 tok=json.loads(req('https://auth.docker.io/token?service=registry.docker.io&scope=repository:library/'+repo+':pull'))['token']
 hd={'Authorization':'Bearer '+tok,'Accept':'application/vnd.oci.image.index.v1+json, application/vnd.docker.distribution.manifest.list.v2+json, application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.v2+json'}
 base='https://registry-1.docker.io/v2/library/'+repo;raw=req(base+'/manifests/'+tag,hd);index=json.loads(raw);index_sha=hashlib.sha256(raw).hexdigest()
 if 'manifests' in index:
  desc=next(m for m in index['manifests'] if m.get('platform',{}).get('os')=='linux' and m['platform'].get('architecture')=='amd64');raw=req(base+'/manifests/'+desc['digest'],hd);assert hashlib.sha256(raw).hexdigest()==desc['digest'].split(':')[-1]
 manifest=json.loads(raw);md='sha256:'+hashlib.sha256(raw).hexdigest();config=manifest['config'];cb,csha=checked(base+'/blobs/'+config['digest'],A/(config['digest'].split(':')[-1]+'.json'),config['digest'],hd);configj=json.loads(cb);layers=[]
 for layer in manifest['layers']:
  data,sha=checked(base+'/blobs/'+layer['digest'],A/(layer['digest'].split(':')[-1]+'.gz'),layer['digest'],hd);layers.append((layer,data))
 target=A/(repo+'-'+tag+'.docker.tar')
 with tarfile.open(target,'w') as tar:
  def add(name,b):
   ti=tarfile.TarInfo(name);ti.size=len(b);ti.mode=0o644;tar.addfile(ti,io.BytesIO(b))
  cn=csha+'.json';add(cn,cb);ln=[]
  for ix,(layer,data) in enumerate(layers):
   unpack=gzip.decompress(data) if data[:2]==b'\x1f\x8b' else data;assert 'sha256:'+hashlib.sha256(unpack).hexdigest()==configj['rootfs']['diff_ids'][ix];name=layer['digest'].split(':')[-1]+'/layer.tar';add(name,unpack);ln.append(name)
  add('manifest.json',json.dumps([{'Config':cn,'RepoTags':[repo+':'+tag],'Layers':ln}]).encode())
 return dict(image='docker.io/library/'+repo+':'+tag,source='https://registry-1.docker.io/v2/library/'+repo,platform='linux/amd64',manifest_digest=md,index_digest='sha256:'+index_sha,config_digest=config['digest'],layer_digests=[x['digest'] for x,_ in layers],archive=target.name,archive_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),all_digests_verified=True)

def docker():
 j=json.loads((T/'docker_static_selection.json').read_text('utf8'));data,sha=checked(j['url'],A/('docker-'+j['version']+'.tgz'));return dict(tool='Docker static',version=j['version'],url=j['url'],sha256=sha,verification='HTTPS official source and observed local SHA256; no independent checksum supplied')
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:
 futs=[p.submit(image,'python','3.13.16-slim-bookworm'),p.submit(image,'redis','8.2.10-bookworm'),p.submit(docker)]
 for future in concurrent.futures.as_completed(futs):
  try:results.append(future.result());(T/'offline_artifact_register.json').write_text(json.dumps(results,indent=2),encoding='utf8');print(json.dumps(results[-1]),flush=True)
  except Exception as e:results.append(dict(error=repr(e)));(T/'offline_artifact_register.json').write_text(json.dumps(results,indent=2),encoding='utf8');print(repr(e),flush=True)
assert len(results)==3 and not any('error' in x for x in results)
