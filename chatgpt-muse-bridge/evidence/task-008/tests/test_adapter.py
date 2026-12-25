import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from adapter import brief_to_timeline
from schema import validate_brief, validate_timeline
brief={"id":"wombat","topic":"Mengapa kotoran wombat berbentuk kubus?","duration":30,"format":"1280x720","language":"id","constraints":[]}
assert validate_brief(brief)["valid"]
tl=brief_to_timeline(brief); assert validate_timeline(tl)["valid"]; assert tl["scenes"][0]["evidence"]=="UNKNOWN"
assert not validate_timeline({"scenes":[{"id":"a","start":0,"duration":10,"visual":"x","camera":"c","transition":"cut","audio":"vo"},{"id":"b","start":5,"duration":10,"visual":"x","camera":"c","transition":"cut","audio":"vo"}]})["valid"]
print("PASS")
import json,pathlib
fixture=json.loads(pathlib.Path(__file__).parent.parent.joinpath("fixtures/wombat_brief.json").read_text())
assert validate_brief(fixture)["valid"]
try:
 brief_to_timeline({"id":"x"}); assert False
except ValueError: pass
