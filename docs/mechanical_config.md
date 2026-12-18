# Konfigurasi Mekanik Kamera & Pan-Tilt

![Konfigurasi Mekanik](mechanical_config.png)

## Deskripsi

## Kamera (Waveshare Case)
- Jenis: 2x kamera bawaan case Waveshare (stereo)
- Resolusi: 640x480 @ 30fps (disarankan)
- Baseline (jarak antar lensa): ~12 cm (sesuai case Waveshare, konfigurable)
- FOV horizontal: ~62 deg
- Mounting: rigid pada bracket stereo, sumbu optik sejajar
- Interface: USB ke Jetson Nano

## Pan-Tilt (Servo MG996R)
- Servo pan  : rentang 0-180 deg (azimut, sumbu vertikal), pin Arduino 10
- Servo tilt : rentang 0-180 deg (elevasi, sumbu horizontal), pin Arduino 9
- Offset nol: pan=90, tilt=90 = tengah
- Kecepatan gerak: konfigurable derajat/detik
- Power: 5V eksternal (MG996R butus arus ~1A/stiil saat gerak)

## Laser (SEN-0020)
- Pin Arduino: Digital 6
- Kontrol: HIGH = nyala, LOW = mati
- Mounting: menempel pada pointer pan-tilt, sejajar dengan sumbu pandang

## Parameter (docs/config.yaml contoh)
baseline_cm: 12.0
fov_h_deg: 62
fov_v_deg: 48.8
pan_center_deg: 90
tilt_center_deg: 90
pan_limit_deg: [0, 180]
tilt_limit_deg: [0, 180]
servo_pwm_min_us: 500
servo_pwm_max_us: 2500
arduino_port: /dev/ttyUSB0
arduino_baud: 115200
pan_pin: 10
tilt_pin: 9
laser_pin: 6