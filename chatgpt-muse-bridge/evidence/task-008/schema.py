import math
def _num(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def validate_brief(b):
 e=[]
 if not isinstance(b,dict): return {"valid":False,"errors":["not_object"]}
 for k in ["id","topic","format","language"]:
  if not isinstance(b.get(k),str) or not b[k]: e.append(k)
 if not _num(b.get("duration")) or b["duration"]<=0:e.append("duration")
 c=b.get("constraints",[])
 if not isinstance(c,list) or any(not isinstance(x,str) for x in c):e.append("constraints")
 return {"valid":not e,"errors":e}
def validate_timeline(t):
 e=[];s=t.get("scenes") if isinstance(t,dict) else None
 if not isinstance(s,list) or not s:return {"valid":False,"errors":["scenes"]}
 prev=0
 for x in s:
  if not isinstance(x,dict):e.append("scene_not_object");continue
  for k in ["id","visual","camera","transition","audio"]:
   if not isinstance(x.get(k),str) or not x[k]:e.append(k)
  if not _num(x.get("start")) or x["start"]<0:e.append("start")
  if not _num(x.get("duration")) or x["duration"]<=0:e.append("duration")
  if _num(x.get("start")) and _num(x.get("duration")):
   if x["start"]<prev:e.append("overlap_or_order")
   prev=max(prev,x["start"]+x["duration"])
  if "evidence" in x and x["evidence"] not in ["OBSERVED","ESTIMATED","UNKNOWN","TESTED_LIMITED"]:e.append("evidence")
 return {"valid":not e,"errors":e,"scenes":len(s)}
