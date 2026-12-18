# Skenario Pengujian (Template)

## Variabel
- Jarak aktual: 30, 60, 100 cm (3 level)
- Posisi horizontal: kiri, tengah, kanan (3 level)
- Ketinggian: rendah, tinggi (2 level)
- Percobaan per kombinasi: >=5
- Total uji minimal: 3 x 3 x 2 x 5 = 90 per mode (stereo & mono)

## Tabel uji
Lihat `tests/test_table.csv`. Isi kolom percobaan 1..5 untuk setiap baris.

## Metrik
- Error jarak = |jarak aktual - jarak estimasi| (cm)
- Pointing error (cm) = jarak euclidean ujung pointer ke target pada bidang sasaran
- Success rate = jumlah berhasil / total percobaan
- Waktu respons = deteksi -> gerak servo menyasarkan (ms)
- Target pindah & hilang: catat apakah pointer kembali menargetkan

## Perbandingan
Jalankan uji yang sama pada mode stereo dan monocular dengan kalibrasi setara (intrinsik kamera sama). Bandingkan error jarak & pointing error antara keduanya.

## Hasil
Simpan log ke `results/response_log.csv` dan ringkasan ke `results/summary.csv` melalui `tests/eval_metrics.py`.
