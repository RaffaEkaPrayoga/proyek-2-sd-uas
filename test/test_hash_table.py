import unittest

import konteks  # noqa: F401
from campuslogix.hash_table import HashTable


class TestHashTable(unittest.TestCase):
    def setUp(self):
        self.t = HashTable(capacity=4)
        self.keys = [f"KRM-2026-{i}" for i in range(1000, 1200)]
        for k in self.keys:
            self.t.insert(k, k.lower())

    def test_insert_dan_search(self):
        self.assertEqual(self.t.size, 200)
        for k in self.keys:
            self.assertEqual(self.t.search(k), k.lower())
        self.assertIsNone(self.t.search("KRM-2026-9999"))

    def test_update_tidak_menambah_size(self):
        self.t.insert(self.keys[0], "baru")
        self.assertEqual((self.t.size, self.t.search(self.keys[0])), (200, "baru"))

    def test_delete(self):
        for k in self.keys[::2]:
            self.assertTrue(self.t.delete(k))
        self.assertFalse(self.t.delete(self.keys[0]))
        self.assertEqual(self.t.size, 100)
        for k in self.keys[1::2]:
            self.assertEqual(self.t.search(k), k.lower())

    def test_load_factor_terjaga(self):
        self.assertLessEqual(self.t.load_factor(), 0.75)


if __name__ == "__main__":
    unittest.main()
