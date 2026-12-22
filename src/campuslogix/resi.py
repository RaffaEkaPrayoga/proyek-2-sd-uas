from datetime import datetime


def buat_resi(tabel, pengirim, penerima, tujuan, berat, tahun=None):
    tahun = tahun or datetime.now().year
    for percobaan in range(100_000):
        sumber = f"{pengirim}|{penerima}|{tujuan}|{float(berat)}|{percobaan}"
        h = tabel.nilai_hash(sumber)
        resi = f"KRM-{tahun}-{h % 10000:04d}"
        if tabel.search(resi) is None:
            return resi, sumber, h, percobaan
    raise RuntimeError("Nomor resi tahun ini sudah habis.")
