# Kontrol Servo

## Antarmuka
- PWM 50 Hz, duty cycle menentukan sudut
- `pulse_us = 500 + (sudut_deg / 180) * 2000` (contoh SG90)
- Driver: RPi.GPIO, gpiozero, atau PCA9685 (I2C)

## Fungsi inti (`src/servo_control.py`)
- `set_angle(channel, deg)` : tulis sudut ke servo
- `move_to(pan_deg, tilt_deg)` : gerakkan kedua servo bersamaan
- `sweep(channel, start, end, step, delay)` : uji rentang servo
- `center()` : kembali ke posisi tengah

## Safety
- Batasi sudut ke limit mekanis
- Gunakan power eksternal untuk servo (hindari reboot host)
- Pastikan GND bersama antara driver & host
