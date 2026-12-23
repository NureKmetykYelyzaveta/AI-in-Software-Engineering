import tempfile,sys,json
from pathlib import Path
from fastapi.testclient import TestClient
from app.main import create_app

def call(method,url,data=None):
 r=client.request(method,url,**({} if data is None else {'json':data}))
 print(json.dumps([method,url,data,r.status_code,r.json()],ensure_ascii=False))
 return r.json()

with tempfile.TemporaryDirectory() as d, TestClient(create_app(Path(d)/'synthetic.db')) as client:
 m=sys.argv[1]
 if m=='M3':
  for title in ['Save button',"O'Brien"]:
   obj=call('POST','/issues',{'title':title,'priority':'high','description':'Опис'})
   call('GET',f"/issues/{obj['id']}")
 else:
  obj=call('POST','/issues',{'title':'Заявка','description':'Опис'})
  u=f"/issues/{obj['id']}"
  if m=='M1':
   call('PATCH',u+'/status',{'status':'CLOSED'})
   call('GET',u)
   call('PATCH',u+'/status',{'status':'OPEN'})
  else:
   assert 999 not in {x['id'] for x in call('GET','/users')}
   call('PATCH',u,{'assignee_id':1})
   call('GET',u)
   call('PATCH',u,{'priority':'high','assignee_id':999})
  call('GET',u)
