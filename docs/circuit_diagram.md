# Diagram Rangkaian

![Diagram Rangkaian](circuit_diagram.png)

## Deskripsi (teks)

```
[Kamera Kiri Waveshare]   [Kamera Kanan Waveshare]
     |                        |
     +--------- USB ----------+
                |
           [Jetson Nano] -- Python OpenCV
                |
           [USB Serial] (TX/RX)
                |
          [Arduino Uno]
       +--------+--------+--------+
       |          |              |
  Servo Pan    Servo Tilt     Laser SEN-0020
   (pin 10)     (pin 9)        (pin 6)
   MG996R       MG996R         5V/GND
       |          |              |
   [5V/GND eksternal servo power, bersama GND Arduino]
```

## Pinout Arduino Uno
- Servo Pan  : Digital Pin 10 (PWM)
- Servo Tilt : Digital Pin 9 (PWM)
- Laser      : Digital Pin 6 (digital HIGH/LOW)
- GND servo  : GND Arduino (bukan GND logis kamera)
- 5V servo   : Power supply eksternal 5V (MG996R arus tinggi)

## Komunikasi
- Jetson Nano <-> Arduino Uno melalui USB Serial (baud 115200)
- Format perintah: `P<pan_deg> T<tilt_deg> L<0|1>\n` (contoh: `P120 T45 L1\n`)
