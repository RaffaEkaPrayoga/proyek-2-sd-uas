# PROYEK 2 CampusLogix STRUKTUR DATA
Anggota :
1. Celsi Nabiva
2. Putra Nova Kurniawan
3. Raffa Eka Prayoga

Sistem logistik kampus dengan Hash Table (Separate Chaining), Graph (Adjacency List, BFS, DFS),
Queue, Stack, dan Linked List. Hanya memakai pustaka bawaan Python (3.8 ke atas).
Semua data bersifat fiktif.

## Struktur

    data/     dataset: 1.000 paket, 20 gedung, 32 jalur
    results/  hasil uji resizing dan traversal
    src/      kode program (paket campuslogix, main.py, buat_hasil.py)
    test/     unit test

## Menjalankan (dari folder proyek-2)

    python src/main.py                    # aplikasi utama
    python src/buat_hasil.py              # perbarui isi results/
    python -m unittest discover -s test   # unit test

Bila ingin memasangnya: `pip install -e .`, lalu jalankan `campuslogix`.
Perubahan lewat menu disimpan ke `data/paket_terkini.csv`. Hapus file itu untuk kembali ke data awal.
