from muse_integration.schema import validate_brief
def brief_to_timeline(brief):
    v=validate_brief(brief)
    if not v["valid"]: raise ValueError(v)
    return {"scenes":[{"id":"s1","start":0,"duration":brief["duration"],"visual":brief["topic"],"camera":"static","transition":"cut","audio":"vo","evidence":"UNKNOWN"}]}
