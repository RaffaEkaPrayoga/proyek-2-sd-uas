import re
import time

from .benchmark import uji_performa
from .data_loader import muat_graf, muat_paket, simpan_paket
from .paket import Paket
from .struktur_data import LinkedList


def pilih_gedung(graf, judul, default=None):
    """Menampilkan daftar gedung bernomor, mengembalikan nama yang dipilih."""
    print(f"\n{judul}")
    for no, nama in enumerate(graf.names, 1):
        print(f"{no:>3}. {nama}")
    while True:
        petunjuk = f" [Enter = {default}]" if default else " (0 = batal)"
        isi = input(f"Nomor gedung{petunjuk}: ").strip()
        if not isi and default:
            return default
        if isi == "0":
            return None
        if isi.isdecimal() and 1 <= int(isi) <= len(graf.names):
            return graf.names[int(isi) - 1]
        print("Pilihan tidak valid.")


def bandingkan(graf, awal, tujuan):
    """Laporan perbandingan BFS dan DFS dalam bentuk teks."""
    baris = [f"Titik awal: {awal}", f"Tujuan    : {tujuan}"]
    _, urutan_bfs = graf.bfs(awal, tujuan)
    for label, cari, urutan in (("BFS", lambda: graf.bfs(awal, tujuan)[0], urutan_bfs),
                                ("DFS", lambda: graf.rute_dfs(awal, tujuan), graf.dfs(awal))):
        mulai = time.perf_counter()
        for _ in range(1000):
            rute = cari()
        rata = (time.perf_counter() - mulai) / 1000 * 1e6
        baris += ["", f"--- {label} ---",
                  "Urutan kunjungan: " + " -> ".join(urutan),
                  "Rute            : " + " -> ".join(rute),
                  f"Jumlah jalur    : {len(rute) - 1} | Jarak: {graf.jarak(rute)} m",
                  f"Waktu cari rute : {rata:.2f} us (rata-rata 1000 kali)"]
    return "\n".join(baris)


def antar(paket, resi, antrean, log):
    paket.status = "Terkirim"
    antrean.remove(resi)
    log.append(f"{resi} terkirim ke {paket.gedung_tujuan}")


def lacak(tabel, graf, antrean, log):
    resi = input("Nomor resi: ").strip().upper()
    paket = tabel.search(resi)
    if paket is None:
        print("Resi tidak ditemukan.")
        return
    print(f"Indeks bucket {tabel._hash(resi)} | {paket.pengirim} -> {paket.penerima} | "
          f"{paket.berat_kg} kg | {paket.status}\nTujuan: {paket.gedung_tujuan}")
    if paket.selesai():
        print("Paket sudah selesai, tidak perlu diantar.")
        return
    rute, _ = graf.bfs("Pos Utama", paket.gedung_tujuan)
    print("Rute:", " -> ".join(rute), f"({max(len(rute) - 2, 0)} transit, {graf.jarak(rute)} m)")
    if input("Sudah diantar? (y/n): ").strip().lower() == "y":
        antar(paket, resi, antrean, log)
        print("Status diubah menjadi Terkirim.")


def tambah(tabel, graf, antrean, urutan, log):
    resi = input("Nomor resi baru: ").strip().upper()
    if not re.fullmatch(r"KRM-\d{4}-\d{4}", resi):
        print("Format resi harus KRM-TAHUN-4 angka, contoh KRM-2026-8841.")
        return
    if tabel.search(resi):
        print("Resi sudah dipakai.")
        return
    pengirim, penerima = input("Pengirim: "), input("Penerima: ")
    tujuan = pilih_gedung(graf, "Gedung tujuan:")
    if tujuan is None:
        return
    try:
        berat = float(input("Berat (kg): "))
    except ValueError:
        print("Berat harus angka.")
        return
    if not 0 < berat <= 1000:
        print("Berat harus di atas 0 dan maksimal 1000 kg.")
        return
    tabel.insert(resi, Paket(pengirim, penerima, tujuan, berat))
    antrean.enqueue(resi)
    urutan.append(resi)
    log.append(f"{resi} ditambahkan")
    print("Paket disimpan.")


def proses_antrean(tabel, graf, antrean, log):
    while antrean.size:
        resi = antrean.dequeue()
        paket = tabel.search(resi)
        if paket is None or paket.selesai():
            continue
        rute, _ = graf.bfs("Pos Utama", paket.gedung_tujuan)
        antar(paket, resi, antrean, log)
        print(f"{resi}: {' -> '.join(rute)}\nSisa antrean: {antrean.size}")
        return
    print("Antrean kosong.")


def main():
    graf = muat_graf()
    tabel, antrean, urutan = muat_paket()
    log = LinkedList()
    tersimpan = 0
    while True:
        if log.size > tersimpan:     # setiap perubahan tercatat di log
            simpan_paket(tabel, urutan)
            tersimpan = log.size
        print(f"\n=== CampusLogix === paket: {tabel.size} | antrean: {antrean.size}")
        print("1. Lacak & antar paket\n2. Tambah paket\n3. Hapus paket\n4. Proses antrean berikutnya")
        print("5. Bandingkan BFS & DFS\n6. Uji performa resizing\n7. Lihat log\n0. Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            lacak(tabel, graf, antrean, log)
        elif pilih == "2":
            tambah(tabel, graf, antrean, urutan, log)
        elif pilih == "3":
            resi = input("Nomor resi: ").strip().upper()
            if tabel.delete(resi):
                antrean.remove(resi)
                log.append(f"{resi} dihapus")
                print("Terhapus.")
            else:
                print("Resi tidak ditemukan.")
        elif pilih == "4":
            proses_antrean(tabel, graf, antrean, log)
        elif pilih == "5":
            awal = pilih_gedung(graf, "Titik awal:", "Pos Utama")
            tujuan = awal and pilih_gedung(graf, "Gedung tujuan:")
            if tujuan:
                print("\n" + bandingkan(graf, awal, tujuan))
        elif pilih == "6":
            uji_performa()
        elif pilih == "7":
            print("\n".join(log) or "Log kosong.")
        elif pilih == "0":
            break
