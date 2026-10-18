from pathlib import Path
import os,sys,subprocess,socket,time,urllib.request,urllib.error,json,re
R=Path(sys.argv[1]) if len(sys.argv)>1 else Path('D:/suyin/m0-11-engineering-foundation'); T=Path('D:/suyin/m0-11-tools-20261018')
E=dict(os.environ,CAMPUS_PROFILE='skeleton',PYTHONDONTWRITEBYTECODE='1');results={}
def port():
 with socket.socket() as s:s.bind(('127.0.0.1',0));return s.getsockname()[1]
def probe(argv,paths,key):
 p=subprocess.Popen(argv,cwd=R,env=E,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,creationflags=subprocess.CREATE_NO_WINDOW)
 try:
  for i in range(80):
   try:urllib.request.urlopen(paths[0][0],timeout=1);break
   except Exception:
    if p.poll() is not None:raise RuntimeError('process exited')
    time.sleep(.15)
  got=[]
  for url,want in paths:
   try:
    with urllib.request.urlopen(url,timeout=3) as response:code=response.status;body=response.read().decode()
   except urllib.error.HTTPError as e:code=e.code;body=e.read().decode()
   assert code==want,(url,code,want);got.append(dict(path=urllib.request.urlparse(url).path if False else url.split(str(apiport if key=='api' else adminport))[-1],status=code,body=body[:350]))
  results[key]=dict(passed=True,responses=got,bound_to='127.0.0.1',external_connections_used=False)
 finally:
  p.terminate()
  try:p.wait(timeout=10)
  except subprocess.TimeoutExpired:p.kill();p.wait()
  results.setdefault(key,{})['spawned_process_stopped']=True
apiport=port();probe([str(R/'.venv/Scripts/python.exe'),'-m','uvicorn','campus_api.main:app','--host','127.0.0.1','--port',str(apiport)],[('http://127.0.0.1:'+str(apiport)+'/health/live',200),('http://127.0.0.1:'+str(apiport)+'/health/ready',503),('http://127.0.0.1:'+str(apiport)+'/posts',404)],'api')
adminport=port();probe([str(T/'node/node.exe'),str(R/'apps/admin/node_modules/vite/bin/vite.js'),'preview','apps/admin','--host','127.0.0.1','--port',str(adminport),'--strictPort'],[('http://127.0.0.1:'+str(adminport)+'/',200)],'admin')
body=results['admin']['responses'][0]['body'];assert '工程骨架' in body and '/assets/' in body
print(json.dumps(results,ensure_ascii=False))
