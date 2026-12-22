import time

from .data_loader import baca_csv
from .hash_table import HashTable


def waktu_cari(tabel, keys, ulang=200):
    mulai = time.perf_counter()
    for _ in range(ulang):
        for k in keys:
            tabel.search(k)
    return (time.perf_counter() - mulai) / (ulang * len(keys)) * 1e6


def uji_performa():
    data = baca_csv("paket_fiktif_1000.csv")
    t = HashTable(max_load=float("inf"))       # resize dipicu manual agar bisa diukur
    keys = []
    print(f"{'n':>5} {'m':>11} {'alpha':>11} {'collision':>11} {'chain':>7} {'cari (us)':>13}")
    for r in data:
        keys.append(r["nomor_resi"])
        t.insert(keys[-1], r)
        if t.load_factor() > 0.75:
            m1, a1, c1, l1, w1 = t.capacity, t.load_factor(), t.collisions(), t.longest_chain(), waktu_cari(t, keys, 50)
            t._resize(t.capacity * 2)
            w2 = waktu_cari(t, keys, 50)
            print(f"{t.size:>5} {f'{m1}->{t.capacity}':>11} {f'{a1:.2f}->{t.load_factor():.2f}':>11} "
                  f"{f'{c1}->{t.collisions()}':>11} {f'{l1}->{t.longest_chain()}':>7} {f'{w1:.2f}->{w2:.2f}':>13}")
    print(f"Akhir: n={t.size}, m={t.capacity}, collision={t.collisions()}")
