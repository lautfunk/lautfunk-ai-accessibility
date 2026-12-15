# SPDX-License-Identifier: MIT
import unittest
from status_demo import classify


class StatusTest(unittest.TestCase):
    def test_healthy(self):
        self.assertEqual(classify({"reachable": True, "fresh": True}), "OK")

    def test_unreachable(self):
        self.assertEqual(classify({"reachable": False, "fresh": True}), "DOWN")

    def test_stale(self):
        self.assertEqual(classify({"reachable": True, "fresh": False}), "STALE")

    def test_missing(self):
        for value in ({}, {"reachable": True}, None, []):
            with self.subTest(value=value):
                self.assertEqual(classify(value), "UNKNOWN")

    def test_no_truthiness_coercion(self):
        for value in (1, "true", 0):
            self.assertEqual(classify({"reachable": value, "fresh": True}), "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
