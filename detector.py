
import cv2
import numpy as np
import config


class ColorTargetDetector:
    def __init__(self):
        self.targets = config.COLOR_TARGETS
        self.priority = config.TARGET_PRIORITY

        self.kernel = cv2.getStructuringElement(
            cv2.MORPH_ELLIPSE,
            (5, 5)
        )

        self.box_colors = {
            "MERAH": (0, 0, 255),
            "HIJAU": (0, 255, 0),
            "KUNING": (0, 255, 255),
        }

    @staticmethod
    def _find_contours(mask):
        """
        Kompatibilitas OpenCV 3 dan OpenCV 4.

        OpenCV 3:
            image, contours, hierarchy

        OpenCV 4:
            contours, hierarchy
        """
        result = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        contours = result[-2]
        hierarchy = result[-1]

        return contours, hierarchy

    def detect(self, frame_bgr):
        if frame_bgr is None or frame_bgr.size == 0:
            return [], None

        h_orig, w_orig = frame_bgr.shape[:2]

        # --------------------------------------------------
        # 1. DOWNSCALE FRAME UNTUK MEMPERCEPAT DETEKSI
        # --------------------------------------------------
        small_w = max(1, w_orig // 2)
        small_h = max(1, h_orig // 2)

        frame_small = cv2.resize(
            frame_bgr,
            (small_w, small_h),
            interpolation=cv2.INTER_NEAREST
        )

        # --------------------------------------------------
        # 2. KONVERSI BGR KE HSV
        # --------------------------------------------------
        blurred = cv2.GaussianBlur(
            frame_small,
            (5, 5),
            0
        )

        hsv = cv2.cvtColor(
            blurred,
            cv2.COLOR_BGR2HSV
        )

        detections = []

        # Faktor skala koordinat untuk resolusi asli
        scale_x = w_orig / float(small_w)
        scale_y = h_orig / float(small_h)

        # --------------------------------------------------
        # 3. DETEKSI BERDASARKAN PRIORITAS WARNA
        # --------------------------------------------------
        for label in self.priority:

            spec = self.targets[label]

            mask = np.zeros(
                hsv.shape[:2],
                dtype=np.uint8
            )

            for lower, upper in spec["ranges"]:

                color_mask = cv2.inRange(
                    hsv,
                    lower,
                    upper
                )

                mask = cv2.bitwise_or(
                    mask,
                    color_mask
                )

            # --------------------------------------------------
            # 4. MORPHOLOGICAL FILTERING
            # --------------------------------------------------
            mask = cv2.morphologyEx(
                mask,
                cv2.MORPH_OPEN,
                self.kernel
            )

            mask = cv2.morphologyEx(
                mask,
                cv2.MORPH_CLOSE,
                self.kernel
            )

            # --------------------------------------------------
            # 5. FIND CONTOURS (OPENCV 3 & 4)
            # --------------------------------------------------
            contours, _ = self._find_contours(mask)

            if not contours:
                continue

            # Ambil kontur terbesar
            largest = max(
                contours,
                key=cv2.contourArea
            )

            area_small = cv2.contourArea(largest)

            # Minimum area disesuaikan dengan skala 1/2
            min_area_small = float(spec["min_area"]) / (
                scale_x * scale_y
            )

            if area_small < min_area_small:
                continue

            # --------------------------------------------------
            # 6. BOUNDING BOX
            # --------------------------------------------------
            x_s, y_s, w_s, h_s = cv2.boundingRect(
                largest
            )

            # --------------------------------------------------
            # 7. CENTROID
            # --------------------------------------------------
            M = cv2.moments(largest)

            if M["m00"] > 0:
                u_s = M["m10"] / M["m00"]
                v_s = M["m01"] / M["m00"]
            else:
                u_s = x_s + w_s / 2.0
                v_s = y_s + h_s / 2.0

            # --------------------------------------------------
            # 8. KEMBALIKAN KE KOORDINAT FRAME ASLI
            # --------------------------------------------------
            u = int(round(u_s * scale_x))
            v = int(round(v_s * scale_y))

            x = int(round(x_s * scale_x))
            y = int(round(y_s * scale_y))

            w = int(round(w_s * scale_x))
            h = int(round(h_s * scale_y))

            area = float(
                area_small * scale_x * scale_y
            )

            # Pastikan koordinat tidak keluar frame
            u = max(0, min(u, w_orig - 1))
            v = max(0, min(v, h_orig - 1))

            x = max(0, min(x, w_orig - 1))
            y = max(0, min(y, h_orig - 1))

            w = max(1, min(w, w_orig - x))
            h = max(1, min(h, h_orig - y))

            detections.append({
                "label": label,
                "u": u,
                "v": v,
                "bbox": (x, y, w, h),
                "area": area,
            })

        # --------------------------------------------------
        # 9. PILIH TARGET AKTIF SESUAI PRIORITAS WARNA
        # --------------------------------------------------
        active_target = (
            detections[0]
            if detections
            else None
        )

        return detections, active_target

    # ------------------------------------------------------
    # VISUALISASI HASIL DETEKSI
    # ------------------------------------------------------
    def draw_detections(
        self,
        frame_bgr,
        detections,
        active_target=None
    ):

        vis = frame_bgr.copy()

        for det in detections:

            label = det["label"]

            x, y, w, h = det["bbox"]

            u = det["u"]
            v = det["v"]

            color = self.box_colors.get(
                label,
                (255, 255, 255)
            )

            is_active = (
                active_target is not None
                and det == active_target
            )

            thickness = 3 if is_active else 1

            # Bounding box
            cv2.rectangle(
                vis,
                (x, y),
                (x + w, y + h),
                color,
                thickness
            )

            # Center point
            cv2.circle(
                vis,
                (u, v),
                5,
                color,
                -1
            )

            # Label
            tag = (
                f"{label} [AKTIF]"
                if is_active
                else label
            )

            cv2.putText(
                vis,
                tag,
                (x, max(20, y - 8)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

        return vis

