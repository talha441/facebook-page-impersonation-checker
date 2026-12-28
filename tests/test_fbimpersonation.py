import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from fbimpersonation import compare
class T(unittest.TestCase):
 def test_fake(self):self.assertGreaterEqual(compare('Cyber Solution BD','https://facebook.com/teamcsbbd','Cyber Solution BD Official','https://facebook.com/teamcsbbd123')['score'],60)
 def test_same(self):self.assertLess(compare('A','https://facebook.com/a','A','https://facebook.com/a')['score'],30)
if __name__=='__main__':unittest.main()
