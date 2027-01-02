import unittest
from agents.matching import match_job


class TestJobMatching(unittest.TestCase):

    def test_full_match(self):
        result = match_job("Python and SAP", ["Python", "SAP"])
        self.assertEqual(result["score"], 100)

    def test_partial_match(self):
        result = match_job("Python", ["Python", "SAP"])
        self.assertEqual(result["score"], 50)

    def test_no_match(self):
        result = match_job("Java", ["Python", "SAP"])
        self.assertEqual(result["score"], 0)

    def test_missing_skills(self):
        result = match_job("Python", ["Python", "SAP"])
        self.assertEqual(result["missing"], ["sap"])

    def test_case_insensitive(self):
        result = match_job("PYTHON", ["python"])
        self.assertEqual(result["score"], 100)


if __name__ == "__main__":
    unittest.main()
