import json
def validate_brief(b):
    req={"id":str,"topic":str,"duration":(int,float),"format":str,"language":str}
    missing=[k for k in req if k not in b]
    bad=[k for k,t in req.items() if k in b and not isinstance(b[k],t)]
    if b.get("duration",0)<=0: bad.append("duration_positive")
    return {"valid":not missing and not bad,"missing":missing,"bad":bad}
def validate_timeline(t):
    scenes=t.get("scenes",[])
    ok=all(all(k in s for k in ["id","start","duration","visual","camera","transition","audio"]) for s in scenes)
    overlap=any(scenes[i]["start"]+scenes[i]["duration"]>scenes[i+1]["start"] for i in range(len(scenes)-1))
    order=all(scenes[i]["start"]<=scenes[i+1]["start"] for i in range(len(scenes)-1))
    return {"valid":bool(scenes) and ok and not overlap and order,"overlap":overlap,"order":order,"scenes":len(scenes)}
