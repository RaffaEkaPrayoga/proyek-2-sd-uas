"""Menyimpan hasil pengujian ke folder results/ (interaktif)."""
import contextlib
import io
from pathlib import Path

from campuslogix.app import bandingkan, pilih_gedung
from campuslogix.benchmark import uji_performa
from campuslogix.data_loader import muat_graf

HASIL = Path(__file__).resolve().parents[1] / "results"


def simpan(nama, teks):
    HASIL.mkdir(exist_ok=True)
    (HASIL / nama).write_text(teks + "\n", encoding="utf-8")
    print("\n" + teks)
    print(f"\nTersimpan di results/{nama}")


def main():
    graf = muat_graf()
    while True:
        print("\n=== Buat Hasil Pengujian ===")
        print("1. Uji resizing Hash Table\n2. Bandingkan BFS & DFS\n0. Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            print("Sedang menguji, tunggu sebentar...")
            keluaran = io.StringIO()
            with contextlib.redirect_stdout(keluaran):
                uji_performa()
            simpan("hasil_resizing.txt", keluaran.getvalue().rstrip())
        elif pilih == "2":
            awal = pilih_gedung(graf, "Titik awal:", "Pos Utama")
            tujuan = awal and pilih_gedung(graf, "Gedung tujuan:")
            if tujuan:
                simpan("hasil_traversal.txt", bandingkan(graf, awal, tujuan))
        elif pilih == "0":
            break


if __name__ == "__main__":
    main()
