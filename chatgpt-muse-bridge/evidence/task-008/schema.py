import json
def validate_brief(b):
    req=["id","topic","duration","format","language"]
    missing=[k for k in req if k not in b]
    return {"valid":not missing,"missing":missing}
def validate_timeline(t):
    scenes=t.get("scenes",[])
    ok=all(all(k in s for k in ["id","start","duration","visual","camera","transition","audio"]) for s in scenes)
    overlap=any(scenes[i]["start"]+scenes[i]["duration"]>scenes[i+1]["start"] for i in range(len(scenes)-1))
    return {"valid":bool(scenes) and ok and not overlap,"overlap":overlap,"scenes":len(scenes)}
if __name__=="__main__":
    brief={"id":"demo","topic":"pelangi","duration":30,"format":"1280x720","language":"id"}
    timeline={"scenes":[{"id":"s1","start":0,"duration":10,"visual":"langit","camera":"dolly","transition":"cut","audio":"vo"}]}
    print(json.dumps({"brief":validate_brief(brief),"timeline":validate_timeline(timeline)}))
