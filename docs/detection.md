# Metode Deteksi Target

## Opsi A: Deteksi Warna (HSV)
- Konversi BGR -> HSV
- Threshold range warna target
- Morfologi (open/close) untuk membersihkan noise
- Kontur terbesar = target
- Titik pusat kontur = koordinat piksel (u, v)

## Opsi B: Marker ArUco
- Deteksi dictionary ARUCO (misal 4X4_50)
- Sudut marker -> pusat marker = (u, v)
- Ukuran marker dikenal -> skala piksel

## Output deteksi
- (u_left, v_left), (u_right, v_right) per frame
- Confidence & timestamp

## Catatan
Pilih satu opsi di `src/detection.py`; ganti implementasi `detect(frame)`.
