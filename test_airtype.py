import unittest

from airtype import detect, experiment


class Detection(unittest.TestCase):
    def test_transient_and_gain_are_not_sustained_changes(self):
        trials = {row["label"]: [t["state"] for t in row["trace"]] for row in experiment()}
        self.assertNotIn("change", trials["Brief flicker"])
        self.assertNotIn("change", trials["Gain shift"])
        self.assertEqual(trials["Movement"].count("change"), 10)
        self.assertEqual(trials["Signal lost"].count("dropout"), 12)

    def test_interruption_restarts_evidence(self):
        pulse = [2, 4, 2, 4]
        rows = [[3] * 4] * 2 + [pulse, pulse, [0] * 4, pulse]
        self.assertEqual(detect(rows, 2)[-1]["state"], "candidate")
