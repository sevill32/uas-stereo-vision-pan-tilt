# Arsitektur Sistem

![Arsitektur Sistem](architecture_diagram.png)

## Alur Data
```
Kamera L (Waveshare)   Kamera R (Waveshare)
        |                        |
   Capture (Jetson Nano)   Capture (Jetson Nano)
        |                        |
   Undistort & Rectify       Undistort & Rectify
        \                      /
         \----------+----------/
                    |
           Deteksi Target (kiri & kanan)
                    |
          Stereo Matching -> Disparitas -> Kedalaman (Z)
                    |
      Triangulasi (X, Y, Z) pada koordinat kamera kiri
                    |
      Transformasi: Kamera -> Dunia -> Sudut Pan/Tilt
                    |
    Kirim perintah via Serial (USB) ke Arduino Uno
                    |
   Arduino Uno: Servo Pan (pin 10), Servo Tilt (pin 9), Laser (pin 6)
                    |
         Gerakkan servo MG996R + nyalakan pointer laser
                    |
      Logging: waktu respons, error, posisi, status laser
```

## Komponen
- `src/detection.py` : deteksi target (warna HSV / ArUco)
- `src/calibration.py` : kalibrasi kamera stereo & monocular
- `src/stereo_depth.py` : estimasi kedalaman stereo
- `src/monocular_depth.py` : estimasi kedalaman monocular (setara kalibrasi)
- `src/coordinate_transform.py` : 3D -> sudut pan-tilt
- `src/serial_link.py` : komunikasi Serial Jetson Nano <-> Arduino Uno
- `src/servo_control.py` : kirim sudut ke Arduino (pan pin 10, tilt pin 9)
- `src/laser_control.py` : nyalakan/matikan laser (pin 6)
- `src/tracker.py` : pelacakan target pindah/hilang
- `src/response_logger.py` : pencatatan waktu respons
- `src/main.py` : loop utama
- `src/arduino/pointer_servo.ino` : firmware Arduino Uno

## Output
- Log CSV: timestamp, mode, jarak_aktual, jarak_estimasi, pan, tilt, laser, pointing_error_cm, success, response_time_ms
- File kalibrasi JSON: intrinsic, extrinsic, R, T, E, F, Q
