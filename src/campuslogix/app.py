import time

from .benchmark import uji_performa
from .data_loader import LogPermanen, muat_graf, muat_paket, simpan_paket
from .paket import STATUS, Paket
from .resi import buat_resi
from .visual import gambar_rute


def pilih_gedung(graf, judul, default=None):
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
    _, urutan_bfs = graf.bfs(awal)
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


def cari(tabel):
    """Cari paket berdasarkan resi dan tampilkan proses hash-nya."""
    resi = input("Nomor resi: ").strip().upper()
    paket, indeks, banding = tabel.search_info(resi)
    h = tabel.nilai_hash(resi)
    print(f"hash({resi}) = {h}\nIndeks bucket = {h} mod {tabel.capacity} = {indeks}")
    print("Isi chain     :", " -> ".join(tabel.chain(indeks)) or "(kosong)")
    print("Perbandingan  :", banding)
    if paket is None:
        print("Resi tidak ditemukan.")
        return None, resi
    print(f"Pengirim      : {paket.pengirim}\nPenerima      : {paket.penerima}\n"
          f"Tujuan        : {paket.gedung_tujuan}\nBerat         : {paket.berat_kg} kg\n"
          f"Status        : {paket.status}")
    return paket, resi


def lacak(tabel, graf, antrean, log):
    paket, resi = cari(tabel)
    if paket is None:
        return
    if paket.selesai():
        print("Paket sudah selesai, tidak perlu diantar.")
        return
    rute, _ = graf.bfs("Pos Utama", paket.gedung_tujuan)
    print("Rute:", " -> ".join(rute), f"({max(len(rute) - 2, 0)} transit, {graf.jarak(rute)} m)")
    gambar_rute(graf, rute)
    if input("Sudah diantar? (y/n): ").strip().lower() == "y":
        antar(paket, resi, antrean, log)
        print("Status diubah menjadi Terkirim.")


def input_wajib(judul):
    while True:
        isi = input(judul).strip()
        if isi:
            return isi
        print("Tidak boleh kosong.")


def tambah(tabel, graf, antrean, urutan, log):
    pengirim, penerima = input_wajib("Pengirim: "), input_wajib("Penerima: ")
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
    resi, sumber, h, percobaan = buat_resi(tabel, pengirim, penerima, tujuan, berat)
    tabel.insert(resi, Paket(pengirim, penerima, tujuan, berat))
    antrean.enqueue(resi)
    urutan.append(resi)
    log.append(f"{resi} ditambahkan")
    hr = tabel.nilai_hash(resi)
    _, indeks, _ = tabel.search_info(resi)
    print(f"\n--- Proses hash ---\n1. Data      : {sumber}\n"
          f"2. hash(data): {h}\n3. Resi      : {h} mod 10000 -> {resi}"
          f" (percobaan ulang: {percobaan})\n4. hash(resi): {hr}\n"
          f"5. Indeks    : {hr} mod {tabel.capacity} = {indeks}\n"
          f"6. Isi chain : {' -> '.join(tabel.chain(indeks))}\n"
          f"Paket disimpan dengan resi {resi}.")


def ubah_status(tabel, antrean, log):
    resi = input("Nomor resi: ").strip().upper()
    paket = tabel.search(resi)
    if paket is None:
        print("Resi tidak ditemukan.")
        return
    print(f"Status sekarang: {paket.status}")
    for no, nama in enumerate(STATUS, 1):
        print(f"{no}. {nama}")
    isi = input("Status baru (0 = batal): ").strip()
    if isi == "0":
        return
    if not (isi.isdecimal() and 1 <= int(isi) <= len(STATUS)):
        print("Pilihan tidak valid.")
        return
    atur_status(paket, resi, STATUS[int(isi) - 1], antrean)
    log.append(f"{resi} status menjadi {paket.status}")
    print("Status diperbarui.")


def atur_status(paket, resi, status, antrean):
    """Ubah status dan jaga antrean tetap konsisten."""
    sebelum_selesai = paket.selesai()
    paket.status = status
    if paket.selesai():
        antrean.remove(resi)
    elif sebelum_selesai:            # dibuka kembali: masuk antrean lagi
        antrean.enqueue(resi)


def proses_antrean(tabel, graf, antrean, log):
    while antrean.size:
        resi = antrean.dequeue()
        paket = tabel.search(resi)
        if paket is None or paket.selesai():
            continue
        rute, _ = graf.bfs("Pos Utama", paket.gedung_tujuan)
        antar(paket, resi, antrean, log)
        print(f"{resi}: {' -> '.join(rute)}\nSisa antrean: {antrean.size}")
        gambar_rute(graf, rute)
        return
    print("Antrean kosong.")


def main():
    graf = muat_graf()
    tabel, antrean, urutan = muat_paket()
    log = LogPermanen()
    tersimpan = log.size
    while True:
        if log.size > tersimpan:     # setiap perubahan tercatat di log
            simpan_paket(tabel, urutan)
            tersimpan = log.size
        print(f"\n=== CampusLogix === paket: {tabel.size} | antrean: {antrean.size}")
        print("1. Cari paket\n2. Lacak & antar paket\n3. Tambah paket (resi otomatis)")
        print("4. Ubah status\n5. Hapus paket\n6. Proses antrean berikutnya")
        print("7. Bandingkan BFS & DFS\n8. Uji performa resizing\n9. Lihat log\n0. Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            cari(tabel)
        elif pilih == "2":
            lacak(tabel, graf, antrean, log)
        elif pilih == "3":
            tambah(tabel, graf, antrean, urutan, log)
        elif pilih == "4":
            ubah_status(tabel, antrean, log)
        elif pilih == "5":
            resi = input("Nomor resi: ").strip().upper()
            if tabel.delete(resi):
                antrean.remove(resi)
                log.append(f"{resi} dihapus")
                print("Terhapus.")
            else:
                print("Resi tidak ditemukan.")
        elif pilih == "6":
            proses_antrean(tabel, graf, antrean, log)
        elif pilih == "7":
            awal = pilih_gedung(graf, "Titik awal:", "Pos Utama")
            tujuan = awal and pilih_gedung(graf, "Gedung tujuan:")
            if tujuan:
                print("\n" + bandingkan(graf, awal, tujuan))
                gambar_rute(graf, graf.bfs(awal, tujuan)[0], "rute_bfs.svg")
                gambar_rute(graf, graf.rute_dfs(awal, tujuan), "rute_dfs.svg")
        elif pilih == "8":
            uji_performa()
        elif pilih == "9":
            print("\n".join(log) or "Log kosong.")
        elif pilih == "0":
            break
