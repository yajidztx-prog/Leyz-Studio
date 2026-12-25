import json,pathlib,unittest
from muse_integration.adapter import brief_to_timeline
from muse_integration.schema import validate_brief,validate_timeline
class T(unittest.TestCase):
 def test_all(self):
  brief=json.loads(pathlib.Path("muse_integration/fixtures/wombat_brief.json").read_text())
  self.assertTrue(validate_brief(brief)["valid"]); tl=brief_to_timeline(brief); self.assertTrue(validate_timeline(tl)["valid"]); self.assertEqual(tl["scenes"][0]["evidence"],"UNKNOWN")
  self.assertFalse(validate_brief({"id":"x"})["valid"])
  with self.assertRaises(ValueError): brief_to_timeline({"id":"x"})
  bad={"scenes":[{"id":"a","start":0,"duration":10,"visual":"x","camera":"c","transition":"cut","audio":"vo"},{"id":"b","start":5,"duration":10,"visual":"x","camera":"c","transition":"cut","audio":"vo"}]}
  self.assertFalse(validate_timeline(bad)["valid"])
if __name__=="__main__": unittest.main()
