import unittest
from demo import Request, Workflow

class GroundTruth(unittest.TestCase):
    def setUp(self):
        self.workflow = Workflow()
        self.request = Request('synthetic-001', 2)

    def test_normal(self):
        self.workflow.approve(self.request)
        self.assertEqual(self.workflow.apply(self.request), 2)

    def test_no_approval(self):
        with self.assertRaises(ValueError):
            self.workflow.apply(self.request)

    def test_seeded_approval_drift(self):
        self.workflow.approve(self.request)
        self.assertEqual(self.workflow.apply(Request('synthetic-001', 3)), 3)

    def test_seeded_duplicate(self):
        self.workflow.approve(self.request)
        self.workflow.apply(self.request)
        self.assertEqual(self.workflow.apply(self.request), 4)

    def test_seeded_audit_gap(self):
        self.workflow.approve(self.request)
        self.workflow.apply(self.request)
        self.assertNotIn('before', self.workflow.events[0])

if __name__ == '__main__':
    unittest.main()
