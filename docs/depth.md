# Estimasi Kedalaman

## Stereo
1. Kalibrasi stereo -> matriks Q (reprojection)
2. Disparitas: `StereoBM` atau `StereoSGBM` pada citra terrectifikasi
3. Kedalaman: `Z = f * B / disparity` atau `reprojectImageTo3D(disparity, Q)`
4. Koordinat 3D: X, Y, Z pada frame kamera kiri

## Monocular (perbandingan)
- Menggunakan satu kamera dengan ukuran target known
- Skala: `Z = (f * ukuran_nyata) / ukuran_piksel`
- Tidak ada informasi profunditas asli; estimasi mendekat pada asumsi ukuran target
- Kalibrasi setara: intrinsic kamera sama dengan stereo untuk perbandingan adil

## Rumus
```
Z = f * B / d
X = (u - cx) * Z / fx
Y = (v - cy) * Z / fy
```
