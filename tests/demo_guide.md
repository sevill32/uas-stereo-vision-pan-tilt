# Panduan Foto, Screenshot & Video Demo

## Foto
1. Rangkaian kamera stereo + servo pan-tilt (sudut pandang depan & samping)
2. Papan cakram untuk kalibrasi pada kedua kamera
3. Target pada posisi uji (kiri/tengah/kanan, rendah/tinggi)
4. Jarak pengukuran 30 / 60 / 100 cm dengan penggaris

## Screenshot
1. Jendela deteksi: bounding box / titik pusat pada citra kiri & kanan
2. Citra disparitas & titik 3D
3. Overlay sudut pan & tilt layar
4. File `results/summary.csv` dibuka sebagai spreadsheet

## Video Demo
Durasi 2-5 menit, mencakup:
- Inisialisasi & kalibrasi singkat
- Pointer mengikuti target diam pada 3 jarak
- Target bergerak (pindah kiri-kanan, naik-turun)
- Target hilang lalu kembali (pelacakan ulang)
- Perbandingan mode stereo vs monocular (pilihan)

## Penamaan file
`results/demo_<mode>_<jarak>cm_<posisi>.mp4`
`results/screenshot_<keterangan>.png`
`docs/foto_*.jpg`
