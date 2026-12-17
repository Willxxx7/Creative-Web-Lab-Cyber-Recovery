import unittest
from generate_recovery import stage, render
class RecoveryTests(unittest.TestCase):
    def test_stages(self):
        self.assertEqual([stage(t) for t in (0,3,7,12,16,21,26)],list(range(7)))
    def test_frame(self):
        self.assertEqual(render(22).size,(1920,1080))
if __name__=="__main__": unittest.main()
