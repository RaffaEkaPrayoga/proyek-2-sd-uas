import csv
from pathlib import Path
from datetime import datetime

from .graph import Graph
from .hash_table import HashTable
from .paket import Paket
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
    tabel, antrean, urutan = HashTable(), Queue(), LinkedList()
    for r in baca_csv(TERKINI if (DATA / TERKINI).exists() else ASLI):
        resi = r.pop("nomor_resi")
        paket = Paket(**r)
        tabel.insert(resi, paket)
        urutan.append(resi)
        if paket.status in ("Menunggu", "Dalam Antrean"):
            antrean.enqueue(resi)
    return tabel, antrean, urutan


def simpan_paket(tabel, urutan):
    tertulis = HashTable()
    with open(DATA / TERKINI, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=KOLOM)
        w.writeheader()
        for resi in urutan:
            paket = tabel.search(resi)
            if paket is not None and not tertulis.search(resi):
                w.writerow({"nomor_resi": resi, **{k: getattr(paket, k) for k in KOLOM[1:]}})
                tertulis.insert(resi, True)

LOG = DATA / "log_pengiriman.txt"
class LogPermanen(LinkedList):
    def _init_(self):
        super()._init_()
        if LOG.exists():
            for baris in LOG.read_text(encoding="utf-8").splitlines():
                super().append(baris)          # muat saja, tanpa menulis ulang

    def append(self, pesan):
        catatan = f"{datetime.now():%Y-%m-%d %H:%M:%S} | {pesan}"
        super().append(catatan)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(catatan + "\n")