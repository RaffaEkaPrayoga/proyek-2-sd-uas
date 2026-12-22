# 🎓 CampusLogix — Sistem Logistik Kampus

<p align="center">
  PROYEK 2 STRUKTUR DATA
  
  Sistem Pengelolaan dan Distribusi Paket di Lingkungan Kampus
</p>

---

## 👥 Anggota Kelompok
 1.  Celsi Nabiva
 2.  Putra Nova Kurniawan
 3.  Raffa Eka Prayoga

---

## 📌 Tentang Proyek

**CampusLogix** merupakan aplikasi simulasi sistem logistik kampus yang dirancang untuk mengelola data paket serta mendukung proses pencarian dan penelusuran lokasi pengiriman antar gedung.

Proyek ini mengimplementasikan beberapa konsep **Struktur Data** dan algoritma dasar menggunakan Python, dengan tujuan memahami bagaimana struktur data dapat digunakan untuk menyelesaikan permasalahan pengelolaan logistik secara terorganisasi dan efisien.

Seluruh data yang digunakan dalam aplikasi ini bersifat **fiktif** dan hanya digunakan untuk keperluan simulasi.

## ⚙️ Struktur Data dan Algoritma

Berikut merupakan struktur data dan algoritma yang diimplementasikan dalam CampusLogix:

| Struktur Data / Algoritma | Implementasi |
|---|---|
| Hash Table | Separate Chaining |
| Graph | Adjacency List |
| Graph Traversal | Breadth-First Search (BFS) dan Depth-First Search (DFS) |
| Queue | Antrean pengiriman paket |
| Stack | Pengelolaan data dengan prinsip LIFO |
| Linked List | Pengelolaan kumpulan data secara berantai |

**Teknologi yang digunakan:**
- Python 3.8 atau lebih baru.
- Pustaka bawaan Python (Standard Library).
- File CSV sebagai media penyimpanan dataset.

## 📁 Struktur Direktori

```text
proyek-2/
│
├── data/
│   ├── paket_fiktif_1000.csv
│   ├── gedung_fiktif.csv
│   └── jalur_fiktif.csv
│
├── results/
│   ├── hasil_resizing.txt
│   └── hasil_traversal.txt
│
├── src/
│   ├── main.py
│   ├── buat_hasil.py
│   │
│   └── campuslogix/
│       ├── paket.py
│       ├── resi.py
│       ├── visual.py
│       ├── struktur_data.py
│       ├── hash_table.py
│       ├── graph.py
│       ├── app.py
│       ├── data_loader.py
│       └── benchmark.py
│
├── test/
│   ├── test_hash_table.py
│   ├── test_graph.py
│   ├── test_paket.py
│   └── konteks.py
│
├── pyproject.toml
└── README.md
```

### 📄 Deskripsi Direktori dan File

| File / Folder | Keterangan |
|---|---|
| `data/` | Menyimpan dataset simulasi berupa 1.000 paket, 20 gedung, dan 32 jalur. |
| `results/` | Menyimpan hasil pengujian resizing Hash Table dan traversal Graph. |
| `src/main.py` | Entry point untuk menjalankan aplikasi utama. |
| `src/buat_hasil.py` | Menjalankan pengujian dan memperbarui hasil pada folder `results/`. |
| `paket.py` | Data paket dan daftar status. |
| `visual.py` | Menggambar peta dan rute ke berkas SVG di `results/`. |
| `resi.py` | Pembuatan nomor resi otomatis dengan fungsi hash. |
| `struktur_data.py` | Implementasi Linked List, Queue, dan Stack. |
| `hash_table.py` | Implementasi Hash Table dengan metode Separate Chaining. |
| `graph.py` | Implementasi Graph menggunakan Adjacency List serta BFS dan DFS. |
| `app.py` | Integrasi struktur data dan pengelolaan menu aplikasi. |
| `data_loader.py` | Membaca dan memuat dataset dari file CSV. |
| `benchmark.py` | Pengujian performa dan resizing Hash Table. |
| `test/` | Berisi unit test untuk menguji implementasi program. |

## 🚀 Instalasi dan Menjalankan Aplikasi

Pastikan Python versi 3.8 atau lebih baru telah terinstal pada perangkat.

**1. Clone repository**

```bash
git clone <URL-REPOSITORY>
```

**2. Masuk ke direktori proyek**

```bash
cd proyek-2-sd-uas-main
```

**3. Jalankan aplikasi utama**

```bash
python src/main.py
```

**4. Menjalankan pengujian**

```bash
python -m unittest discover -s test
```

**5. Memperbarui hasil pengujian**

```bash
python src/buat_hasil.py
```

### Alternatif: Instalasi sebagai Package

Proyek juga dapat dipasang dalam mode editable menggunakan:

```bash
pip install -e .
```

Setelah instalasi berhasil, aplikasi dapat dijalankan melalui perintah:

```bash
campuslogix
```

## 📋 Menu Aplikasi

1. Cari paket (menampilkan nilai hash, indeks bucket, isi chain)
2. Lacak & antar paket
3. Tambah paket (nomor resi dibuat otomatis)
4. Ubah status
5. Hapus paket
6. Proses antrean berikutnya
7. Bandingkan BFS & DFS
8. Uji performa resizing
9. Lihat log
0. Keluar

### Pembuatan Nomor Resi

`XXXX = hash(pengirim|penerima|tujuan|berat|percobaan) mod 10000`, menghasilkan `KRM-TAHUN-XXXX`.
Jika resi sudah dipakai, `percobaan` dinaikkan. Kapasitas: 10.000 resi per tahun.

## 💾 Penyimpanan Data

Setiap perubahan data paket melalui menu aplikasi akan disimpan secara otomatis ke:

```text
data/paket_terkini.csv
```

Jika ingin mengembalikan data ke kondisi awal, cukup hapus file `paket_terkini.csv`. Aplikasi akan kembali menggunakan dataset awal yang tersedia.

## 🧪 Pengujian

Pengujian dilakukan untuk memastikan struktur data dan algoritma berjalan sesuai dengan fungsinya.

Beberapa aspek yang diuji meliputi:

- Operasi penyimpanan dan pencarian pada Hash Table.
- Penanganan collision menggunakan Separate Chaining.
- Proses resizing pada Hash Table.
- Representasi Graph menggunakan Adjacency List.
- Penelusuran Graph menggunakan BFS dan DFS.

Hasil pengujian resizing dan traversal dapat dilihat pada direktori `results/`.

---

<p align="center">
  **CampusLogix**
  
  *Implementasi Struktur Data untuk Simulasi Logistik Kampus*
  
  Dibuat sebagai bagian dari Proyek 2 Mata Kuliah Struktur Data.
</p>
