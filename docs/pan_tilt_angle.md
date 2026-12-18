# Konversi Koordinat 3D ke Sudut Pan-Tilt

## Rumus
Dengan target (X, Y, Z) pada koordinat kamera (sumbu Z ke depan):

```
pan_rad   = atan2(X, Z)          ; azimut horizontal
tilt_rad  = atan2(-Y, sqrt(X^2+Z^2))  ; elevasi vertikal
```

Konversi ke derajat servo:
```
pan_deg   = pan_center_deg + deg(pan_rad) * gain_pan
tilt_deg  = tilt_center_deg + deg(tilt_rad) * gain_tilt
```

Batasi ke rentang servo `[0, 180]`.

## Parameter transformasi (dari kalibrasi)
- `fx, fy, cx, cy` : intrinsic kamera kiri
- `R, T` : rotasi & translasi kamera kanan terhadap kiri
- `Q` : matriks reprojection 3D
- `baseline_cm` : jarak antar kamera
- `pan_center_deg, tilt_center_deg` : sudut nol mekanik
- `gain_pan, gain_tilt` : skala derajat servo per derajat sudut

Format simpan: `docs/calibration.json`
