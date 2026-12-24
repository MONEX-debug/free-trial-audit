"""Tests for skills/free-trial-audit/scripts/trial_dates.py (stdlib only)."""

import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills" / "free-trial-audit" / "scripts" / "trial_dates.py"
)


def run(*args):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True, text=True, check=True,
    )
    return {
        key.strip(): value.strip()
        for key, value in (
            line.split(":", 1)
            for line in result.stdout.strip().splitlines()
        )
    }


class TrialDatesTest(unittest.TestCase):
    def test_fourteen_day_trial_defaults(self):
        dates = run("--start", "2026-12-24", "--days", "14")
        self.assertEqual(dates["conversion"], "2027-01-07")
        self.assertEqual(dates["cancel_by"], "2027-01-06")
        self.assertEqual(dates["reminder"], "2027-01-04")

    def test_custom_buffer_and_reminder(self):
        dates = run("--start", "2026-12-24", "--days", "7",
                    "--buffer", "2", "--remind", "3")
        self.assertEqual(dates["conversion"], "2026-12-31")
        self.assertEqual(dates["cancel_by"], "2026-12-29")
        self.assertEqual(dates["reminder"], "2026-12-26")

    def test_rejects_non_positive_days(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT),
             "--start", "2026-12-24", "--days", "0"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
