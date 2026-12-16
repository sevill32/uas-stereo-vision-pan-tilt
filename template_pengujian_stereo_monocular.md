# FORMULIR PENGUJIAN STEREO / BINOCULAR DAN MONOCULAR
## Sistem Stereo Vision Pan-Tilt Pointing — Proyek UAS

Nama penguji: ______________________________  
Tanggal: ______________________________  
Perangkat / kamera: ______________________________  
Versi program / commit: ______________________________  
Target yang diuji: ______________________________  
Ukuran area target: ______ cm × ______ cm  
Kriteria berhasil: titik pointer berada di dalam area target yang ditentukan.

---

# A. KONFIGURASI PENGUJIAN

## A1. Kondisi perangkat

| Komponen | Keterangan |
|---|---|
| Komputer / Jetson | |
| Kamera kiri | |
| Kamera kanan | |
| Resolusi pengujian | |
| FPS | |
| Arduino / komunikasi serial | |
| Servo pan dan tilt | |
| Pointer | |
| Kalibrasi kamera | |
| File kalibrasi monocular | |
| File kalibrasi stereo | |
| Baseline stereo (mm) | |
| Metode estimasi jarak monocular | |
| Ukuran fisik target yang diketahui (jika dipakai) | |

## A2. Definisi posisi

Tentukan dan pertahankan posisi target yang sama untuk kedua metode.

| Posisi | Definisi / koordinat relatif | Ketinggian |
|---|---|---|
| Kiri - Rendah | | Rendah |
| Tengah - Rendah | | Rendah |
| Kanan - Rendah | | Rendah |
| Kiri - Tinggi | | Tinggi |
| Tengah - Tinggi | | Tinggi |
| Kanan - Tinggi | | Tinggi |

Jarak aktual diukur dari: __________________________________________  
Titik referensi kamera yang digunakan: ______________________________

---

# B. DATA PENGUJIAN 18 KOMBINASI

Petunjuk:
- Isi satu tabel percobaan untuk setiap kombinasi.
- Lakukan minimal 5 percobaan pada setiap kombinasi.
- Catat jarak aktual menggunakan meteran.
- Catat jarak estimasi dalam cm.
- Catat pointing error pada bidang permukaan target dalam cm.
- Isi berhasil dengan YA atau TIDAK.
- Waktu respons dihitung sejak target pertama kali terdeteksi sampai pointer mencapai posisi tujuan.
- Jika pengukuran gagal / tidak valid, tulis GAGAL dan jelaskan pada catatan. Jangan menghapus percobaan gagal.

## B1. Daftar 18 kombinasi

| Kode | Jarak target | Posisi horizontal | Ketinggian |
|---|---:|---|---|
| K01 | 30 cm | Kiri | Rendah |
| K02 | 30 cm | Tengah | Rendah |
| K03 | 30 cm | Kanan | Rendah |
| K04 | 30 cm | Kiri | Tinggi |
| K05 | 30 cm | Tengah | Tinggi |
| K06 | 30 cm | Kanan | Tinggi |
| K07 | 60 cm | Kiri | Rendah |
| K08 | 60 cm | Tengah | Rendah |
| K09 | 60 cm | Kanan | Rendah |
| K10 | 60 cm | Kiri | Tinggi |
| K11 | 60 cm | Tengah | Tinggi |
| K12 | 60 cm | Kanan | Tinggi |
| K13 | 100 cm | Kiri | Rendah |
| K14 | 100 cm | Tengah | Rendah |
| K15 | 100 cm | Kanan | Rendah |
| K16 | 100 cm | Kiri | Tinggi |
| K17 | 100 cm | Tengah | Tinggi |
| K18 | 100 cm | Kanan | Tinggi |

---

# C. LEMBAR PERCOBAAN — SALIN UNTUK SETIAP KOMBINASI

Kode kombinasi: __________  
Metode: MONOCULAR / STEREO (BINOCULAR)  
Target / warna: __________  
Jarak aktual hasil meteran (cm): __________  
Posisi horizontal: KIRI / TENGAH / KANAN  
Ketinggian: RENDAH / TINGGI  
Tanggal dan waktu: __________

| Percobaan | Jarak estimasi (cm) | Error jarak absolut (cm) | Pointing error (cm) | Berhasil? YA/TIDAK | Waktu respons (s) | Catatan |
|---:|---:|---:|---:|---|---:|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |

Rata-rata jarak estimasi (cm): __________  
Rata-rata error jarak absolut (cm): __________  
Rata-rata pointing error (cm): __________  
Jumlah berhasil: ______ dari 5  
Success rate (%): __________  
Rata-rata waktu respons (s): __________

Catatan kondisi pengujian:
____________________________________________________________________
____________________________________________________________________

---

# D. REKAPITULASI 18 KOMBINASI — STEREO / BINOCULAR

| Kode | Jarak aktual (cm) | Rata-rata estimasi (cm) | Rata-rata error jarak (cm) | Rata-rata pointing error (cm) | Berhasil / 5 | Success rate (%) | Rata-rata respons (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| K01 | 30 | | | | | | |
| K02 | 30 | | | | | | |
| K03 | 30 | | | | | | |
| K04 | 30 | | | | | | |
| K05 | 30 | | | | | | |
| K06 | 30 | | | | | | |
| K07 | 60 | | | | | | |
| K08 | 60 | | | | | | |
| K09 | 60 | | | | | | |
| K10 | 60 | | | | | | |
| K11 | 60 | | | | | | |
| K12 | 60 | | | | | | |
| K13 | 100 | | | | | | |
| K14 | 100 | | | | | | |
| K15 | 100 | | | | | | |
| K16 | 100 | | | | | | |
| K17 | 100 | | | | | | |
| K18 | 100 | | | | | | |

---

# E. REKAPITULASI 18 KOMBINASI — MONOCULAR

| Kode | Jarak aktual (cm) | Rata-rata estimasi (cm) | Rata-rata error jarak (cm) | Rata-rata pointing error (cm) | Berhasil / 5 | Success rate (%) | Rata-rata respons (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| K01 | 30 | | | | | | |
| K02 | 30 | | | | | | |
| K03 | 30 | | | | | | |
| K04 | 30 | | | | | | |
| K05 | 30 | | | | | | |
| K06 | 30 | | | | | | |
| K07 | 60 | | | | | | |
| K08 | 60 | | | | | | |
| K09 | 60 | | | | | | |
| K10 | 60 | | | | | | |
| K11 | 60 | | | | | | |
| K12 | 60 | | | | | | |
| K13 | 100 | | | | | | |
| K14 | 100 | | | | | | |
| K15 | 100 | | | | | | |
| K16 | 100 | | | | | | |
| K17 | 100 | | | | | | |
| K18 | 100 | | | | | | |

---

# F. PENGUJIAN PERPINDAHAN TARGET

Metode: MONOCULAR / STEREO (BINOCULAR)  
Jumlah pengulangan: __________

| Uji | Perpindahan target | Berhasil mengikuti? | Waktu respons (s) | Target hilang? | Catatan |
|---:|---|---|---:|---|---|
| 1 | Tengah → Kiri | | | | |
| 2 | Kiri → Kanan | | | | |
| 3 | Kanan → Tengah | | | | |
| 4 | Rendah → Tinggi | | | | |
| 5 | Tinggi → Rendah | | | | |

---

# G. PENGUJIAN TARGET HILANG DAN DETEKSI KEMBALI

| Uji | Metode | Target hilang terdeteksi? | Waktu deteksi kehilangan (s) | Servo masuk kondisi aman? | Target terdeteksi kembali? | Catatan |
|---:|---|---|---:|---|---|---|
| 1 | Stereo | | | | | |
| 2 | Stereo | | | | | |
| 3 | Monocular | | | | | |
| 4 | Monocular | | | | | |

---

# H. RUMUS PERHITUNGAN

## H1. Error absolut jarak

Error jarak setiap percobaan:

Error absolut = |Jarak estimasi − Jarak aktual|

Rata-rata error jarak:

Rata-rata error = jumlah seluruh error absolut / jumlah percobaan valid

## H2. Pointing error

Jika koordinat titik pointer dan pusat target diukur pada bidang target:

Pointing error = √[(x_pointer − x_target)² + (y_pointer − y_target)²]

Gunakan satuan cm untuk seluruh koordinat.

## H3. Success rate

Success rate (%) = (jumlah percobaan berhasil / jumlah seluruh percobaan) × 100%

Tetapkan batas area target sebelum pengujian dan gunakan batas yang sama untuk kedua metode.

## H4. Waktu respons

Waktu respons = waktu pointer mencapai posisi tujuan − waktu target pertama kali terdeteksi

Gunakan definisi kondisi “mencapai posisi tujuan” yang konsisten pada semua percobaan.

---

# I. RINGKASAN PERBANDINGAN METODE

| Parameter | Monocular | Stereo / Binocular |
|---|---:|---:|
| Rata-rata error jarak keseluruhan (cm) | | |
| Rata-rata pointing error keseluruhan (cm) | | |
| Success rate keseluruhan (%) | | |
| Rata-rata waktu respons (s) | | |
| Jumlah percobaan valid | | |
| Jumlah percobaan gagal | | |

## Ringkasan berdasarkan jarak

| Jarak | Error jarak monocular (cm) | Error jarak stereo (cm) | Pointing error monocular (cm) | Pointing error stereo (cm) |
|---|---:|---:|---:|---:|
| 30 cm | | | | |
| 60 cm | | | | |
| 100 cm | | | | |

## Kesimpulan pengujian

1. Metode dengan rata-rata error jarak lebih kecil:
   ________________________________________________________________

2. Metode dengan rata-rata pointing error lebih kecil:
   ________________________________________________________________

3. Metode dengan success rate lebih tinggi:
   ________________________________________________________________

4. Metode dengan waktu respons lebih cepat:
   ________________________________________________________________

5. Pengaruh informasi kedalaman stereo terhadap pointing:
   ________________________________________________________________
   ________________________________________________________________

6. Kendala selama pengujian:
   ________________________________________________________________
   ________________________________________________________________

---

# J. CATATAN PENTING

1. Jangan mengisi hasil berdasarkan perkiraan. Gunakan hasil pengukuran aktual.
2. Jangan menghapus percobaan yang gagal; tandai sebagai gagal dan tulis alasannya.
3. Gunakan target, ukuran target, posisi, jarak, pencahayaan, dan kriteria keberhasilan yang sama untuk membandingkan monocular dan stereo.
4. Kalibrasi monocular dan stereo harus sesuai dengan kamera serta resolusi yang digunakan.
5. Pastikan kalibrasi stereo sudah valid sebelum mengumpulkan data final.
6. Jarak aktual harus diukur dari titik referensi kamera yang konsisten ke permukaan target.
7. Untuk setiap kombinasi, lakukan minimal lima percobaan per metode.
8. Jika menguji beberapa warna target, catat hasil setiap warna secara terpisah.
9. Catat konfigurasi perangkat lunak dan parameter pengujian agar eksperimen dapat diulang.
