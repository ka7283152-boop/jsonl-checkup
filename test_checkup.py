import unittest
from checkup import check


class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(list(check([b'{"id":0}'], ["id"])), [])

    def test_bad_rows(self):
        rows = [b'{}', b'[]', b'', b'{"x":NaN}', b'{"a":{"b":1,"b":2}}', bytes([255])]
        self.assertEqual([n for n, _ in check(rows)], [2, 3, 4, 5, 6])

    def test_required(self):
        self.assertEqual(list(check([b'{}'], ["id"])), [(1, "missing id")])

    def test_empty(self):
        self.assertEqual(list(check([])), [(0, "empty input")])
