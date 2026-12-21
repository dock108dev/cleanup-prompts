import subprocess
import sys
import unittest


class Publication(unittest.TestCase):
    def test_pause_during_export(self):
        output = subprocess.check_output([sys.executable, "publish.py"], text=True)
        active = next(line for line in output.splitlines() if line.startswith("active "))
        self.assertEqual(
            active,
            "active attempts 3 started 0 refused 3 query_ms [] B sees 7 elapsed_ms 10000",
        )
