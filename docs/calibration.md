# Format Hasil Kalibrasi & Parameter Transformasi

## File: docs/calibration.json
```json
{
  "stereo": {
    "image_size": [640, 480],
    "baseline_cm": 12.0,
    "K_left": [[fx,0,cx],[0,fy,cy],[0,0,1]],
    "K_right": [[fx,0,cx],[0,fy,cy],[0,0,1]],
    "dist_left": [k1,k2,p1,p2,k3],
    "dist_right": [k1,k2,p1,p2,k3],
    "R": [[r00,r01,r02],[r10,r11,r12],[r20,r21,r22]],
    "T": [tx, ty, tz],
    "E": [[...],[...],[...]],
    "F": [[...],[...],[...]],
    "Q": [[q00,q01,q02,q03],[q10,q11,q12,q13],[q20,q21,q22,q23],[q30,q31,q32,q33]],
    "R1": [...], "P1": [...], "R2": [...], "P2": [...]
  },
  "monocular": {
    "K": [[fx,0,cx],[0,fy,cy],[0,0,1]],
    "dist": [k1,k2,p1,p2,k3],
    "target_real_size_cm": 5.0
  },
  "transform": {
    "pan_center_deg": 90,
    "tilt_center_deg": 90,
    "gain_pan": 1.0,
    "gain_tilt": 1.0,
    "pan_limit_deg": [0,180],
    "tilt_limit_deg": [0,180]
  }
}
```

## Prosedur kalibrasi
1. Tangkap gambar papan cakram (checkerboard) pada kedua kamera di banyak pose
2. `cv2.calibrateCamera` per kamera -> K, dist
3. `cv2.stereoCalibrate` -> R, T, E, F
4. `cv2.stereoRectify` -> R1, R2, P1, P2, Q
5. Simpan ke JSON
