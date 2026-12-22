import unittest

import konteks  # noqa: F401
from campuslogix.data_loader import muat_graf
from campuslogix.paket import Paket
from campuslogix.struktur_data import Queue


class TestPaketDanAntrean(unittest.TestCase):
    def test_status_selesai(self):
        paket = Paket("A", "B", "Student Center", "2.5")
        self.assertFalse(paket.selesai())
        paket.status = "Terkirim"
        self.assertTrue(paket.selesai())

    def test_antrean_fifo_dan_remove(self):
        q = Queue()
        for x in "abcd":
            q.enqueue(x)
        q.remove("d")
        q.remove("b")
        q.enqueue("e")
        self.assertEqual([q.dequeue() for _ in range(q.size)], ["a", "c", "e"])

    def test_rute_dfs_bersambung(self):
        g = muat_graf()
        rute = g.rute_dfs("Pos Utama", "Klinik Kampus")
        self.assertEqual((rute[0], rute[-1]), ("Pos Utama", "Klinik Kampus"))
        self.assertGreater(g.jarak(rute), 0)


if __name__ == "__main__":
    unittest.main()
