import unittest

import konteks  # noqa: F401
from campuslogix.data_loader import muat_graf


class TestGraph(unittest.TestCase):
    def setUp(self):
        self.g = muat_graf()

    def test_ukuran_graf(self):
        self.assertEqual(len(self.g.names), 20)
        self.assertEqual(sum(len(a) for a in self.g.adj) // 2, 32)

    def test_dfs_menjangkau_semua_gedung(self):
        urutan = self.g.dfs("Pos Utama")
        self.assertEqual(sorted(urutan), sorted(self.g.names))

    def test_bfs_transit_paling_sedikit(self):
        rute, _ = self.g.bfs("Pos Utama", "Gedung Psikologi Harmoni")
        self.assertEqual(len(rute) - 1, 4)
        self.assertEqual((rute[0], rute[-1]), ("Pos Utama", "Gedung Psikologi Harmoni"))


if __name__ == "__main__":
    unittest.main()
