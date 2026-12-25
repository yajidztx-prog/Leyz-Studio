import json,math,pathlib,unittest
from ..adapter import brief_to_timeline
from ..schema import validate_brief,validate_timeline
class T(unittest.TestCase):
 def brief(self): return json.loads((pathlib.Path(__file__).resolve().parents[1]/"fixtures/wombat_brief.json").read_text())
 def test_valid_brief(self): self.assertTrue(validate_brief(self.brief())["valid"])
 def test_valid_timeline(self): self.assertTrue(validate_timeline(brief_to_timeline(self.brief()))["valid"])
 def test_nan_rejected(self): b=self.brief();b["duration"]=math.nan;self.assertFalse(validate_brief(b)["valid"])
 def test_bool_rejected(self): b=self.brief();b["duration"]=True;self.assertFalse(validate_brief(b)["valid"])
 def test_constraints_rejected(self): b=self.brief();b["constraints"]=[1];self.assertFalse(validate_brief(b)["valid"])
 def test_malformed_scene(self): self.assertFalse(validate_timeline({"scenes":[1]})["valid"])
 def test_overlap(self): self.assertFalse(validate_timeline({"scenes":[{"id":"a","start":0,"duration":2,"visual":"v","camera":"c","transition":"cut","audio":"vo"},{"id":"b","start":1,"duration":2,"visual":"v","camera":"c","transition":"cut","audio":"vo"}]})["valid"])
if __name__=="__main__":unittest.main()
