import unittest
from flowcore.engine import run


class EngineTests(unittest.TestCase):
    def test_dependency_order(self):
        data = {'nodes': [
            {'id':'out','type':'sum','inputs':['a','b']},
            {'id':'a','type':'constant','value':2},
            {'id':'b','type':'constant','value':3}]}
        self.assertEqual(run(data)['out'], 5)

    def test_cycle(self):
        with self.assertRaisesRegex(ValueError, 'cycle'):
            run({'nodes':[{'id':'a','type':'collect','inputs':['a']}]})

    def test_unknown_dependency(self):
        with self.assertRaises(ValueError):
            run({'nodes':[{'id':'a','type':'collect','inputs':['b']}]})
