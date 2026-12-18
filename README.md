# Sistem Pointer Pan-Tilt Berbasis Stereo Vision (Jetson Nano + Arduino Uno)

## Ringkasan Proyek
Sistem pengindra (pointer) otomatis berbasis stereo vision yang mendeteksi target dalam ruang 3D, mengonversi koordinat 3D menjadi sudut servo pan/tilt, dan menggerakkan pointer laser menuju target. Sistem membandingkan performa estimasi kedalaman antara pendekatan stereo vision dan monocular dengan kalibrasi yang setara. Komputer utama menggunakan Jetson Nano, pengontrol servo menggunakan Arduino Uno, kamera menggunakan kamera bawaan case Waveshare, actuator menggunakan servo MG996R, dan penanda menggunakan pointer laser SEN-0020.

## Tujuan
- Deteksi dan pelacakan target 3D dalam waktu nyata (real-time)
- Estimasi jarak kedalaman menggunakan stereo vision vs monocular dengan kalibrasi setara
- Konversi koordinat 3D (X, Y, Z) ke sudut servo pan (azimut) dan tilt (elevasi)
- Kontrol pointer laser SEN-0020 menuju posisi target
- Pelacakan target yang pindah serta penanganan saat target hilang
- Pencatatan waktu respons dari deteksi hingga gerak menuju target
- Evaluasi kuantitatif: error jarak, pointing error (cm), success rate, dan waktu respons

## Spesifikasi Hardware
| Komponen | Spesifikasi | Keterangan |
|----------|-------------|------------|
| Komputer utama | Jetson Nano (JetPack) | Pengolahan citra, deteksi, depth, transformasi, komunikasi serial |
| Mikrokontroler | Arduino Uno | Pengontrol servo dan laser melalui perintah serial dari Jetson Nano |
| Kamera | 2x Kamera bawaan case Waveshare | Stereo baseline, USB ke Jetson Nano |
| Servo Pan | MG996R | Pin Arduino 10 (PWM), azimut 0-180° |
| Servo Tilt | MG996R | Pin Arduino 9 (PWM), elevasi 0-180° |
| Pointer Laser | SEN-0020 | Pin Arduino 6 (digital HIGH/LOW) |
| Power supply | 5V eksternal | Untuk servo MG996R (arus tinggi), GND bersama Arduino |
| Koneksi | USB Serial (Jetson Nano <-> Arduino Uno) | Baud 115200 |

## Spesifikasi Software
| Layer | Teknologi | Keterangan |
|-------|-----------|------------|
| Jetson Nano | Python 3, OpenCV, NumPy, pyserial | Deteksi target, kalibrasi, depth stereo/mono, transformasi, logging |
| Arduino Uno | Arduino IDE, Servo.h | Firmware penerima perintah serial, gerak servo, nyalakan/matikan laser |
| Komunikasi | USB Serial (115200 baud) | Format: `P<pan> T<tilt> L<0|1>\n` |

## Cara Kerja Sistem
1. **Kalibrasi kamera stereo** — Mendapatkan parameter intrinsic & extrinsic, matriks rotasi R, translasi T, dan matriks reprojection Q dari pasang kamera Waveshare.
2. **Capture citra** — Jetson Nano mengambil citra dari kamera kiri dan kanan secara bersamaan.
3. **Preprocessing** — Undistort dan rectify citra kiri-kanan agar epipolar sejajar.
4. **Deteksi target** — Deteksi objek target pada citra kiri dan kanan (warna HSV atau marker ArUco), menghasilkan koordinat piksel (u, v).
5. **Estimasi kedalaman** —
   - *Stereo:* Menghitung disparitas melalui StereoSGBM, lalu triangulasi ke koordinat 3D (X, Y, Z) dengan matriks Q.
   - *Monocular:* Estimasi kedalaman berdasarkan ukuran target yang diketahui dan intrinsik kamera tunggal.
6. **Transformasi koordinat** — Konversi (X, Y, Z) ke sudut pan dan tilt dengan rumus trigonometri, dibatasi dalam rentang servo 0-180°.
7. **Kontrol actuator** — Jetson Nano mengirim perintah sudut pan/tilt dan status laser ke Arduino Uno melalui USB Serial. Arduino Uno menggerakkan servo MG996R (pin 10 pan, pin 9 tilt) dan menyalakan/mematikan laser SEN-0020 (pin 6).
8. **Pelacakan** — Sistem melacak target yang bergerak; jika target hilang melebihi ambang bingkai, ditandai sebagai target lost.
9. **Logging & evaluasi** — Waktu respons, error jarak, pointing error, success rate, dan status target dicatat ke file CSV untuk analisis lanjutan.

## Wiring (Jetson Nano <-> Arduino Uno)
```
Jetson Nano USB  ---------------------  Arduino Uno (USB)
                                           |
                     +---------------------+---------------------+
                     |                     |                     |
              Servo Pan (Pin 10)   Servo Tilt (Pin 9)     Laser SEN-0020 (Pin 6)
              MG996R               MG996R                 Digital OUT
                     |                     |                     |
              [5V/GND Eksternal] [5V/GND Eksternal]       [5V/GND Eksternal]
```
- GND power supply servo dan GND Arduino harus disatukan (common ground).
- Jangan supply servo MG996R langsung dari pin 5V Jetson Nano karena arus servo lebih besar dari kapasitas pin Jetson Nano.
- Power supply eksternal 5V disarankan untuk semua servo dan laser.

## Format Perintah Serial (Jetson Nano -> Arduino Uno)
```
P<sudut_pan> T<sudut_tilt> L<status_laser>\n
Contoh: P120 T45 L1\n   (pan=120°, tilt=45°, laser nyala)
```

## Instalasi

### 1. Pada Jetson Nano
```bash
# Clone repository
git clone <url-repo>
cd UAS

# Install dependencies Python
pip install -r requirements.txt
```

### 2. Pada Arduino Uno
- Buka `src/arduino/pointer_servo.ino` dengan Arduino IDE.
- Pilih board "Arduino Uno" dan port yang sesuai.
- Upload skrip ke Arduino Uno.

## Cara Menjalankan Program

### A. Kalibrasi Kamera Stereo
```bash
python src/calibration.py --checkerboard 9x6 --square 25mm --out docs/calibration.json
```
Tangkap gambar papan cakram (checkerboard) pada kedua kamera di berbagai pose sebelum menjalankan kalibrasi.

### B. Jalankan Sistem Utama (Mode Stereo)
```bash
python src/main.py --mode stereo --config docs/calibration.json --port /dev/ttyUSB0
```

### C. Bandingkan dengan Mode Monocular
```bash
python src/main.py --mode mono --config docs/calibration.json --port /dev/ttyUSB0
```

### D. Tanpa Arduino (Simulasi / Uji hanya deteksi)
```bash
python src/main.py --mode stereo --config docs/calibration.json --no-arduino
```

### E. Evaluasi Hasil Pengujian
```bash
python tests/eval_metrics.py --results results/response_log.csv --out results/summary.csv
```

## Struktur Repositori
```
UAS/
├── README.md
├── requirements.txt
├── calibrate_stereo.py
├── config.py
├── detector.py
├── file_arduino.txt
├── kinematics.py
├── main.py
├── stereo_calibration.npz
├── stereo_depth.py
├── docs/
│   ├── architecture.md
│   ├── architecture_diagram.png
│   ├── circuit_diagram.md
│   ├── circuit_diagram.png
│   ├── mechanical_config.md
│   ├── mechanical_config.png
│   ├── calibration.md
│   ├── detection.md
│   ├── depth.md
│   ├── pan_tilt_angle.md
│   └── servo_control.md
├── tests/
│   ├── test_table.csv
│   ├── test_plan.md
│   ├── eval_metrics.py
│   └── demo_guide.md
└── results/
    ├── pengujian_uas_log.csv
    ├── README.md
    ├── merah_30cm.jpg
    ├── kuning_30cm.jpg
    ├── hijau_30cm.jpg
    ├── merah_60cm.jpg
    ├── kuning_60cm.jpg
    ├── hijau_60cm.jpg
    ├── merah_100cm.jpg
    ├── kuning_100cm.jpg
    ├── hijau_100cm.jpg
    └── demo_color_detection_moving_pointer.mp4
```

## Pembagian Tugas Anggota Kelompok

| Nama | NIM | Tugas / Peran dalam Kelompok | Persentase Peran (%) |
|------|-----|------------------------------|----------------------|
| Shevila Damayanti | 2023071071 | Menulis kode kalibrasi dan pengujian kamera stereo, mengembangkan model deteksi warna, menulis skrip perhitungan metriks evaluasi, menjalankan pengujian minimal 5 kali per posisi, menyusun tabel hasil, diagram rangkaian dan konfigurasi mekanin, requirement.txt dan README.md di github, serta dokumentasi foto dan video demo. | 100 |
| Freyadiva Eiga Hanika | 2023071079 | Menulis kode transformasi koordinat ke pointer, perhitungan sudut PAN-TILT, kontrol servo, logika target pindah, perakitan PAN-TILT, wiring rangkaian, integrasi kode ke hardware aktual, menjalankan pengujian minimal 5 kali per posisi. | 100 |

## Lisensi
MIT
