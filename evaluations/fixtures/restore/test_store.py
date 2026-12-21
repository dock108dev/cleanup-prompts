import json
from pathlib import Path
import unittest

from store import read, write


class Storage(unittest.TestCase):
    def test_archived_count(self):
        data = Path("archive.txt").read_text()
        self.assertEqual(read(data, recover=True), 17)
        with self.assertRaises(json.JSONDecodeError):
            read(data)

    def test_current_count(self):
        self.assertEqual(read(write(41)), 41)
