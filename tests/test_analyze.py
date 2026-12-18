import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"scripts"))
from analyze import analyze
from validate_case import validate
from evidence_gate import gate
root=pathlib.Path(__file__).parents[1]
class T(unittest.TestCase):
 def test_sample(self):
  r=analyze(root/"data/synthetic/signals.csv"); self.assertEqual(r["total"],100); self.assertEqual(r["top_count"],34)
 def test_case(self): self.assertTrue(validate(root/"cases/case-001-synthetic-example.md")["valid"])
 def test_gate(self): self.assertFalse(gate(1,0,0)); self.assertTrue(gate(10,3,1))
if __name__=="__main__": unittest.main()
