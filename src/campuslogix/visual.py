import webbrowser
from html import escape
from pathlib import Path

from .data_loader import baca_csv

HASIL = Path(__file__).resolve().parents[2] / "results"


def gambar_rute(graf, rute, nama_file="rute.svg", folder=HASIL, buka=True):
    gedung = baca_csv("gedung_fiktif.csv")
    kode = {r["nama_gedung"]: r["id_gedung"] for r in gedung}
    posisi = [(int(r["x"]), int(r["y"])) for r in gedung]
    nomor = [graf.index.search(nama) for nama in rute]
    jalur_rute = {frozenset(p) for p in zip(nomor, nomor[1:])}

    garis, sorot, label = [], [], []
    for i, tetangga in enumerate(graf.adj):
        for j, jarak in tetangga:
            if i > j:
                continue
            (x1, y1), (x2, y2) = posisi[i], posisi[j]
            dipakai = frozenset((i, j)) in jalur_rute
            gaya = 'stroke="#d62828" stroke-width="7"' if dipakai else 'stroke="#bbb" stroke-width="2"'
            (sorot if dipakai else garis).append(
                f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {gaya}/>')
            label.append(f'<text x="{(x1 + x2) // 2}" y="{(y1 + y2) // 2}" class="jarak">{jarak}</text>')

    titik = []
    for i, (x, y) in enumerate(posisi):
        if i not in nomor:
            warna, teks = "#d6e6f5", "#111"
        elif i == nomor[0]:
            warna, teks = "#2a9d8f", "#fff"       # titik awal
        elif i == nomor[-1]:
            warna, teks = "#d62828", "#fff"       # tujuan
        else:
            warna, teks = "#ffd166", "#111"       # transit
        titik.append(f'<circle cx="{x}" cy="{y}" r="34" fill="{warna}" stroke="#234" stroke-width="2"/>'
                     f'<text x="{x}" y="{y}" class="kode" fill="{teks}">{kode[graf.names[i]]}</text>')
        if i in nomor:                            # urutan langkah
            titik.append(f'<circle cx="{x + 30}" cy="{y - 30}" r="15" fill="#111"/>'
                         f'<text x="{x + 30}" y="{y - 30}" class="kode" fill="#fff">{nomor.index(i) + 1}</text>')

    legenda = [f'<text x="1400" y="{150 + 36 * n}">{r["id_gedung"]}  {escape(r["nama_gedung"])}</text>'
               for n, r in enumerate(gedung)]
    judul = f"{rute[0]} ke {rute[-1]}: {len(rute) - 1} jalur, {graf.jarak(rute)} m"
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1850 1220" '
           'font-family="Arial" font-size="24">'
           '<style>.kode{text-anchor:middle;dominant-baseline:central;font-weight:bold;font-size:20px}'
           '.jarak{text-anchor:middle;dominant-baseline:central;font-size:18px;'
           'paint-order:stroke;stroke:#fff;stroke-width:6px}</style>'
           '<rect width="1850" height="1220" fill="#fff"/>'
           f'<text x="40" y="50" font-size="30" font-weight="bold">{escape(judul)}</text>'
           + "".join(garis + sorot + label + titik + legenda) + "</svg>")

    Path(folder).mkdir(exist_ok=True)
    berkas = Path(folder) / nama_file
    berkas.write_text(svg, encoding="utf-8")
    print(f"Gambar rute: {berkas}")
    if buka:
        webbrowser.open(berkas.as_uri())
    return berkas
