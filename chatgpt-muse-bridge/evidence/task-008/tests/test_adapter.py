from adapter import brief_to_timeline
from schema import validate_brief, validate_timeline
brief={"id":"wombat","topic":"Mengapa kotoran wombat berbentuk kubus?","duration":30,"format":"1280x720","language":"id","constraints":[]}
assert validate_brief(brief)["valid"]
tl=brief_to_timeline(brief)
assert validate_timeline(tl)["valid"]
assert tl["scenes"][0]["evidence"]=="UNKNOWN"
print("PASS")
