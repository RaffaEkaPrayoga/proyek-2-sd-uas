import tempfile
import unittest
import xml.etree.ElementTree as ET

import konteks  # noqa: F401
from campuslogix.app import atur_status
from campuslogix.data_loader import muat_graf
from campuslogix.hash_table import HashTable
from campuslogix.paket import Paket
from campuslogix.resi import buat_resi
from campuslogix.struktur_data import Queue
from campuslogix.visual import gambar_rute


class TestFitur(unittest.TestCase):
    def test_resi_unik_walau_data_sama(self):
        t = HashTable()
        hasil = []
        for _ in range(300):
            resi = buat_resi(t, "A", "B", "Student Center", 1, tahun=2026)[0]
            self.assertRegex(resi, r"^KRM-2026-\d{4}$")
            t.insert(resi, True)
            hasil.append(resi)
        self.assertEqual(len(set(hasil)), 300)

    def test_search_info(self):
        t = HashTable()
        t.insert("KRM-2026-0001", "x")
        nilai, indeks, banding = t.search_info("KRM-2026-0001")
        self.assertEqual((nilai, banding), ("x", 1))
        self.assertIn("KRM-2026-0001", t.chain(indeks))

    def test_bfs_tanpa_tujuan_menjangkau_semua(self):
        g = muat_graf()
        self.assertEqual(len(g.bfs("Pos Utama")[1]), len(g.names))

    def test_status_menjaga_antrean(self):
        q, p = Queue(), Paket("A", "B", "Student Center", 1)
        q.enqueue("r")
        atur_status(p, "r", "Dibatalkan", q)
        self.assertEqual(q.size, 0)
        atur_status(p, "r", "Menunggu", q)
        atur_status(p, "r", "Dalam Pengiriman", q)
        self.assertEqual(q.size, 1)

    def test_gambar_rute(self):
        g = muat_graf()
        rute = g.bfs("Pos Utama", "Klinik Kampus")[0]
        with tempfile.TemporaryDirectory() as folder:
            isi = gambar_rute(g, rute, folder=folder, buka=False).read_text(encoding="utf-8")
        ET.fromstring(isi)
        self.assertEqual(isi.count('stroke="#d62828" stroke-width="7"'), len(rute) - 1)


if __name__ == "__main__":
    unittest.main()
