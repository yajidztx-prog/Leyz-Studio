import json,pathlib,unittest
from ..adapter import brief_to_timeline
from ..schema import validate_brief,validate_timeline
class T(unittest.TestCase):
 def test_all(self):
  root=pathlib.Path(__file__).resolve().parents[1];brief=json.loads((root/"fixtures/wombat_brief.json").read_text());self.assertTrue(validate_brief(brief)["valid"]);tl=brief_to_timeline(brief);self.assertTrue(validate_timeline(tl)["valid"]);self.assertFalse(validate_brief({"id":"x"})["valid"])
if __name__=="__main__":unittest.main()
