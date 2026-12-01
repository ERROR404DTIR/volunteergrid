import unittest
from main import audit_csv

class VolunteerGridTests(unittest.TestCase):
    def test_detects_overlapping_assignment(self):
        data="volunteer,role,start,end\nSam,desk,2026-01-01T09:00,2026-01-01T11:00\nSam,setup,2026-01-01T10:30,2026-01-01T12:00\n"
        report=audit_csv(data)
        self.assertEqual(len(report["conflicts"]),1)
        self.assertEqual(report["valid_rows"],2)
    def test_rejects_reversed_time(self):
        data="volunteer,role,start,end\nLee,door,2026-01-01T12:00,2026-01-01T10:00\n"
        self.assertEqual(len(audit_csv(data)["errors"]),1)
    def test_requires_columns(self):
        with self.assertRaises(ValueError): audit_csv("name,start\nSam,2026-01-01T09:00\n")

if __name__=="__main__": unittest.main()
