from .benchmark import uji_performa
from .data_loader import muat_graf, muat_paket, simpan_paket
from .struktur_data import LinkedList


def lacak(tabel, graf, log):
    resi = input("Nomor resi: ").strip().upper()
    paket = tabel.search(resi)
    if paket is None:
        print("Resi tidak ditemukan.")
        return
    print(f"Indeks bucket {tabel._hash(resi)} | {paket['pengirim']} -> {paket['penerima']} | "
          f"{paket['berat_kg']} kg | {paket['status']}\nTujuan: {paket['gedung_tujuan']}")
    if paket["status"] in ("Terkirim", "Dibatalkan"):
        if input("Paket sudah selesai. Hapus dari sistem? (y/n): ").lower() == "y":
            tabel.delete(resi)
            log.append(f"{resi} dihapus")
        return
    rute, _ = graf.bfs("Pos Utama", paket["gedung_tujuan"])
    print("Rute:", " -> ".join(rute), f"({len(rute) - 2} transit, {graf.jarak(rute)} m)")
    if input("Sudah diantar? (y/n): ").lower() == "y":
        tabel.delete(resi)
        log.append(f"{resi} terkirim ke {paket['gedung_tujuan']}")
        print("Paket dihapus dari Hash Table.")


def tambah(tabel, graf, antrean, urutan, log):
    resi = input("Nomor resi baru: ").strip().upper()
    if not resi or tabel.search(resi):
        print("Resi kosong atau sudah dipakai.")
        return
    pengirim, penerima = input("Pengirim: "), input("Penerima: ")
    tujuan = input("Gedung tujuan: ").strip()
    if graf.index.search(tujuan) is None:
        print("Gedung tidak ada di peta.")
        return
    try:
        berat = float(input("Berat (kg): "))
    except ValueError:
        print("Berat harus angka.")
        return
    tabel.insert(resi, {"pengirim": pengirim, "penerima": penerima, "gedung_tujuan": tujuan,
                        "berat_kg": berat, "status": "Menunggu"})
    antrean.enqueue(resi)
    urutan.append(resi)
    log.append(f"{resi} ditambahkan")
    print("Paket disimpan.")


def proses_antrean(tabel, graf, antrean, log):
    while antrean.size:
        resi = antrean.dequeue()
        paket = tabel.search(resi)
        if paket is None:                        # sudah dihapus lewat menu lain
            continue
        rute, _ = graf.bfs("Pos Utama", paket["gedung_tujuan"])
        paket["status"] = "Terkirim"
        log.append(f"{resi} terkirim ke {paket['gedung_tujuan']}")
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
            lacak(tabel, graf, log)
        elif pilih == "2":
            tambah(tabel, graf, antrean, urutan, log)
        elif pilih == "3":
            resi = input("Nomor resi: ").strip().upper()
            if tabel.delete(resi):
                log.append(f"{resi} dihapus")
                print("Terhapus.")
            else:
                print("Resi tidak ditemukan.")
        elif pilih == "4":
            proses_antrean(tabel, graf, antrean, log)
        elif pilih == "5":
            tujuan = input("Gedung tujuan: ").strip()
            if graf.index.search(tujuan) is None:
                print("Gedung tidak ada di peta.")
                continue
            rute, urutan = graf.bfs("Pos Utama", tujuan)
            print("\nBFS urutan kunjungan:", " -> ".join(urutan))
            print("BFS rute:", " -> ".join(rute))
            print("\nDFS urutan kunjungan:", " -> ".join(graf.dfs("Pos Utama")))
        elif pilih == "6":
            uji_performa()
        elif pilih == "7":
            print("\n".join(log) or "Log kosong.")
        elif pilih == "0":
            break
