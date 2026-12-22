import csv
from pathlib import Path

from .graph import Graph
from .hash_table import HashTable
from .struktur_data import LinkedList, Queue

DATA = Path(__file__).resolve().parents[2] / "data"
ASLI = "paket_fiktif_1000.csv"
TERKINI = "paket_terkini.csv"    # hasil perubahan; dataset asli tetap utuh
KOLOM = ["nomor_resi", "pengirim", "penerima", "gedung_tujuan", "berat_kg", "status"]


def baca_csv(nama):
    with open(DATA / nama, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def muat_graf():
    g = Graph()
    for r in baca_csv("gedung_fiktif.csv"):
        g.add_vertex(r["nama_gedung"])
    for r in baca_csv("jalur_fiktif.csv"):
        g.add_edge(r["gedung_asal"], r["gedung_tujuan"], int(r["jarak_meter"]))
    return g


def muat_paket():
    """Memakai data terkini bila sudah ada, jika belum memakai dataset asli."""
    tabel, antrean, urutan = HashTable(), Queue(), LinkedList()
    for r in baca_csv(TERKINI if (DATA / TERKINI).exists() else ASLI):
        resi = r.pop("nomor_resi")
        r["berat_kg"] = float(r["berat_kg"])
        tabel.insert(resi, r)
        urutan.append(resi)
        if r["status"] in ("Menunggu", "Dalam Antrean"):
            antrean.enqueue(resi)
    return tabel, antrean, urutan


def simpan_paket(tabel, urutan):
    """Menulis isi Hash Table ke CSV sesuai urutan awal."""
    tertulis = HashTable()
    with open(DATA / TERKINI, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=KOLOM)
        w.writeheader()
        for resi in urutan:
            paket = tabel.search(resi)
            if paket is not None and not tertulis.search(resi):
                w.writerow({"nomor_resi": resi, **paket})
                tertulis.insert(resi, True)
