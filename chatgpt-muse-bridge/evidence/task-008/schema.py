def validate_brief(b):
    errors=[]
    if not isinstance(b,dict): return {"valid":False,"errors":["not_object"]}
    for k in ["id","topic","format","language"]:
        if not isinstance(b.get(k),str) or not b[k]: errors.append(k)
    if not isinstance(b.get("duration"),(int,float)) or isinstance(b.get("duration"),bool) or b.get("duration",0)<=0: errors.append("duration")
    if "constraints" in b and not isinstance(b["constraints"],list): errors.append("constraints")
    return {"valid":not errors,"errors":errors}
def validate_timeline(t):
    errors=[]; scenes=t.get("scenes") if isinstance(t,dict) else None
    if not isinstance(scenes,list) or not scenes: return {"valid":False,"errors":["scenes"]}
    prev_end=0
    for s in scenes:
        for k in ["id","visual","camera","transition","audio"]:
            if not isinstance(s.get(k),str) or not s[k]: errors.append(k)
        if not isinstance(s.get("start"),(int,float)) or s.get("start",-1)<0: errors.append("start")
        if not isinstance(s.get("duration"),(int,float)) or s.get("duration",0)<=0: errors.append("duration")
        if s.get("start",0)<prev_end: errors.append("overlap_or_order")
        prev_end=max(prev_end,s.get("start",0)+s.get("duration",0))
        if "evidence" in s and s["evidence"] not in ["OBSERVED","ESTIMATED","UNKNOWN","TESTED_LIMITED"]: errors.append("evidence")
    return {"valid":not errors,"errors":errors,"scenes":len(scenes)}
