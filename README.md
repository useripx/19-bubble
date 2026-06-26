<div align="center">

# 🔍 Search Algorithms in Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/19-Search-Algorithms?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Implementasi algoritma pencarian (Binary Search dan Linear Search) menggunakan Python dasar.**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Kelas 1J*

---

</div>

## 📖 Deskripsi

**Proyek 19** adalah aplikasi CLI sederhana berbahasa Python yang berfokus pada struktur data dan algoritma, khususnya **Algoritma Pencarian** (*Search Algorithms*). Meskipun direktori proyek ini bernama *bubble* (yang mungkin diasosiasikan dengan *Bubble Sort*), kode utamanya mendemonstrasikan bagaimana mencari posisi indeks dari suatu nilai dalam array/list menggunakan metode **Binary Search** dan perbandingan dengan pencarian linear biasa.

## ✨ Fitur Utama

- ⚡ **Binary Search** — Fungsi utama pada `maina.py` yang membagi list menjadi dua bagian (kiri dan kanan) secara iteratif untuk menemukan nilai tengah (Mid) dengan kompleksitas waktu `O(log n)`. List diurutkan terlebih dahulu menggunakan metode `.sort()`.
- 🔎 **Linear Search** — Fungsi opsional pada `moduls.py` yang mendemonstrasikan metode `enumerate` untuk mencari nilai indeks secara berurutan dengan kompleksitas waktu `O(n)`.
- 🧩 **Modular Code** — Memisahkan algoritma utama di `maina.py` dan mengeksekusinya menggunakan proses pemanggilan fungsi (*import*) di `find.py`.

## 📁 Struktur Proyek

```
19. bubble/
├── find.py         # Skrip eksekusi (Meminta input user & memanggil fungsi)
├── maina.py        # Skrip utama yang berisi algoritma Binary Search
└── moduls.py       # Skrip opsional yang berisi algoritma Linear Search
```

## 🚀 Cara Menjalankan

### Prasyarat
Tidak ada modul tambahan yang dibutuhkan. Aplikasi ini murni menggunakan Python bawaan (Standard Library). Pastikan Python 3 sudah terinstal.

### Menjalankan Program (Binary Search)
Buka terminal/Command Prompt, masuk ke dalam folder proyek, lalu jalankan file eksekusinya:

```bash
python find.py
```

### Cara Kerja Program
1. Saat dijalankan, program akan mencetak data diri dan array awal yang sudah diurutkan (contoh: `[1, 2, 3, 4, 5]`).
2. Program akan meminta input angka (*"Masukkan angka:"*).
3. Anda masukkan salah satu angka yang ada dalam array, lalu tekan Enter.
4. Program akan mencari angka tersebut dan mengembalikan nilainya (contoh: `Ditemukan pada index 2`).

### Menguji Linear Search
Jika Anda ingin melihat implementasi pencarian biasa tanpa metode bagi-dua:
```bash
python moduls.py
```

## 📸 Contoh Output

```text
Nama: Yogi Ario Pratama
NPM: 2313020004
Kelas: 1J
Materi: Binnary Search

[1, 2, 3, 4, 5]
Masukkan angka: 4
Ditemukan pada index 3
```

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| Algoritma 1 | Binary Search Iterative (`While loop`) |
| Algoritma 2 | Linear Search (`For-loop` dengan `Enumerate`) |
| Interface | CLI (Command Line Interface) / Terminal |

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi
Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**
- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

<div align="center">
  <br>
  <em>Terima kasih atas kunjungannya. Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP</em>
</div>
