import subprocess,socket,time,urllib.request,urllib.error,json,sys,os
with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
p=subprocess.Popen([sys.executable,'-m','uvicorn','campus_api.main:app','--host','127.0.0.1','--port',str(port)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 for i in range(60):
  try:urllib.request.urlopen('http://127.0.0.1:'+str(port)+'/health/live',timeout=1);break
  except Exception:time.sleep(.1)
 got={}
 for path,want in [('/health/live',200),('/health/ready',503),('/posts',404)]:
  try:
   with urllib.request.urlopen('http://127.0.0.1:'+str(port)+path,timeout=2) as r:status=r.status
  except urllib.error.HTTPError as e:status=e.code
  assert status==want;got[path]=status
 print(json.dumps({'linux_uvicorn_http':got,'real_external_services_claim':False}))
finally:p.terminate();p.wait(timeout=10)
