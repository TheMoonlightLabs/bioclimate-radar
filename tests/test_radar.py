import unittest
from bioclimate_radar.cli import TOPICS, fetch_radar, summarize_records


class TestBioClimateRadar(unittest.TestCase):
    def test_topics_non_empty(self):
        self.assertIn("carbon_fixation", TOPICS)
        self.assertIn("plastic_biodegradation", TOPICS)
        self.assertEqual(len(TOPICS), 5)

    def test_invalid_topic_raises(self):
        with self.assertRaises(ValueError):
            fetch_radar("nonexistent_topic")

    def test_summarize_records_formats_cleanly(self):
        sample = [
            {
                "title": "Engineered CETCH cycle in E. coli",
                "year": 2024,
                "source": "europepmc",
                "citations": 12,
                "url": "https://doi.org/10.1000/example",
            }
        ]
        out = summarize_records(sample)
        self.assertIn("Engineered CETCH cycle in E. coli", out)
        self.assertIn("citations: 12", out)
        self.assertIn("https://doi.org/10.1000/example", out)


if __name__ == "__main__":
    unittest.main()
