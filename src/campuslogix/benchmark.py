import time

from .data_loader import baca_csv
from .hash_table import HashTable


def waktu_cari(tabel, keys, ulang=50, putaran=5):
    terbaik = float("inf")
    for _ in range(putaran):
        mulai = time.perf_counter()
        for _ in range(ulang):
            for k in keys:
                tabel.search(k)
        terbaik = min(terbaik, time.perf_counter() - mulai)
    return terbaik / (ulang * len(keys)) * 1e6


def uji_performa():
    awal = time.perf_counter()
    data = baca_csv("paket_fiktif_1000.csv")
    t = HashTable(max_load=float("inf"))       # resize dipicu manual agar bisa diukur
    keys = []
    waktu_insert = 0.0
    print("UJI RESIZING (sb = sebelum, sd = sesudah, us = mikrodetik, ms = milidetik)")
    print(f"{'data':>5} {'ukuran tabel':>13} {'collision sb/sd':>16} {'cari sb (us)':>13} "
          f"{'cari sd (us)':>13} {'rehash (ms)':>12}")
    for r in data:
        keys.append(r["nomor_resi"])
        mulai = time.perf_counter()
        t.insert(keys[-1], r)
        waktu_insert += time.perf_counter() - mulai
        if t.load_factor() > 0.75:
            m1, c1, w1 = t.capacity, t.collisions(), waktu_cari(t, keys)
            mulai = time.perf_counter()
            t._resize(t.capacity * 2)
            rehash = (time.perf_counter() - mulai) * 1000
            w2 = waktu_cari(t, keys)
            print(f"{t.size:>5} {f'{m1} -> {t.capacity}':>13} {f'{c1} / {t.collisions()}':>16} "
                  f"{w1:>13.3f} {w2:>13.3f} {rehash:>12.3f}")
    print(f"\nAkhir: data={t.size}, ukuran={t.capacity}, load factor={t.load_factor():.2f}, "
          f"collision={t.collisions()}, chain terpanjang={t.longest_chain()}")
    print(f"Total waktu insert (tanpa rehash): {waktu_insert * 1000:.3f} ms")
    print(f"Rata-rata pencarian akhir        : {waktu_cari(t, keys):.3f} us")
    uji_load_factor(data)
    bandingkan_hash(data)
    print(f"\nTotal durasi pengujian: {time.perf_counter() - awal:.2f} detik")


def rata_banding(tabel):
    total = 0
    for cur in tabel.buckets:
        posisi = 0
        while cur:
            posisi += 1
            total += posisi
            cur = cur.next
    return total / tabel.size


def uji_load_factor(data):
    """Data sama, ukuran tabel berbeda, tanpa resize."""
    keys = [r["nomor_resi"] for r in data]
    print("\nPENGARUH LOAD FACTOR (1000 data, tanpa resizing)")
    print(f"{'ukuran':>7} {'load factor':>12} {'collision':>10} {'chain maks':>11} "
          f"{'rata banding':>13} {'cari (us)':>10}")
    for m in (4, 16, 64, 256, 1024, 2048):
        t = HashTable(m, max_load=float("inf"))
        for k in keys:
            t.insert(k, True)
        print(f"{m:>7} {t.load_factor():>12.2f} {t.collisions():>10} {t.longest_chain():>11} "
              f"{rata_banding(t):>13.2f} {waktu_cari(t, keys, 10):>10.3f}")


class HashJumlahAscii(HashTable):
    """Pembanding: hash naif berupa jumlah kode ASCII."""
    def _hash(self, key):
        return sum(map(ord, key)) % self.capacity


def bandingkan_hash(data):
    print("\nPERBANDINGAN FUNGSI HASH (1000 data, ukuran 2048)")
    for nama, kelas in (("Jumlah ASCII", HashJumlahAscii), ("Polynomial rolling", HashTable)):
        t = kelas(2048)
        for r in data:
            t.insert(r["nomor_resi"], True)
        print(f"{nama:<20} collision={t.collisions():>4}  chain maks={t.longest_chain()}")
