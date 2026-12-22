import contextlib
from pathlib import Path

from campuslogix.benchmark import uji_performa
from campuslogix.data_loader import muat_graf

HASIL = Path(__file__).resolve().parents[1] / "results"


def main():
    HASIL.mkdir(exist_ok=True)
    with open(HASIL / "hasil_resizing.txt", "w", encoding="utf-8") as f, contextlib.redirect_stdout(f):
        uji_performa()

    graf = muat_graf()
    awal, tujuan = "Pos Utama", "Gedung Psikologi Harmoni"
    rute, urutan_bfs = graf.bfs(awal, tujuan)
    baris = [
        f"Titik awal : {awal}",
        f"Tujuan BFS : {tujuan}",
        "",
        "BFS urutan kunjungan: " + " -> ".join(urutan_bfs),
        "BFS rute: " + " -> ".join(rute) + f" ({graf.jarak(rute)} m)",
        "",
        "DFS urutan kunjungan: " + " -> ".join(graf.dfs(awal)),
    ]
    (HASIL / "hasil_traversal.txt").write_text("\n".join(baris) + "\n", encoding="utf-8")
    print("Hasil disimpan di folder results/")


if __name__ == "__main__":
    main()
