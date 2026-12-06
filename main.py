"""Realtime webcam edge detection with Sobel and Laplacian."""

import argparse
import sys

import cv2
import numpy as np


WINDOW_NAME = "Webcam Edge Detection - Sobel & Laplacian"
PANEL_WIDTH = 480


def _ignore_trackbar_event(_: int) -> None:
    """OpenCV requires a callback for each trackbar."""


def _threshold_response(response: np.ndarray, threshold: int) -> np.ndarray:
    response = cv2.convertScaleAbs(response, alpha=0.25)
    return cv2.threshold(response, threshold, 255, cv2.THRESH_BINARY)[1]


def detect_sobel(gray: np.ndarray, threshold: int) -> np.ndarray:
    """Return a binary edge map from the Sobel gradient magnitude."""
    gradient_x = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gradient_y = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    return _threshold_response(cv2.magnitude(gradient_x, gradient_y), threshold)


def detect_laplacian(gray: np.ndarray, threshold: int) -> np.ndarray:
    """Return a binary edge map from the absolute Laplacian response."""
    return _threshold_response(cv2.Laplacian(gray, cv2.CV_32F, ksize=3), threshold)


def make_comparison_frame(
    frame: np.ndarray,
    sobel_threshold: int,
    laplacian_threshold: int,
    blur_level: int,
    fps: float = 0.0,
    camera_index: int = 0,
) -> np.ndarray:
    """Build labeled result panels and a live processing-status bar."""
    height = max(1, round(frame.shape[0] * PANEL_WIDTH / frame.shape[1]))
    display_frame = cv2.resize(frame, (PANEL_WIDTH, height), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(display_frame, cv2.COLOR_BGR2GRAY)
    kernel_size = 0 if blur_level == 0 else blur_level * 2 + 1
    if kernel_size > 1:
        gray = cv2.GaussianBlur(gray, (kernel_size, kernel_size), 0)

    edges = (detect_sobel(gray, sobel_threshold), detect_laplacian(gray, laplacian_threshold))
    comparison = np.zeros((height + 32, PANEL_WIDTH * 3, 3), dtype=np.uint8)
    comparison[:height, :PANEL_WIDTH] = display_frame
    for index, edge_map in enumerate(edges, 1):
        panel = comparison[:height, index * PANEL_WIDTH : (index + 1) * PANEL_WIDTH]
        if edge_map.shape != (height, PANEL_WIDTH):
            edge_map = cv2.resize(edge_map, (PANEL_WIDTH, height), interpolation=cv2.INTER_AREA)
        cv2.cvtColor(edge_map, cv2.COLOR_GRAY2BGR, dst=panel)

    preprocessing = "Gray > Gaussian" if kernel_size else "Gray (no blur)"
    labels = (
        ("WEBCAM | ORIGINAL", "BGR input", ""),
        ("SOBEL", f"{preprocessing} > Gx, Gy", "Magnitude > binary threshold"),
        ("LAPLACIAN", f"{preprocessing} > Laplacian", "Absolute value > binary threshold"),
    )
    for index, lines in enumerate(labels):
        x = index * PANEL_WIDTH
        cv2.rectangle(comparison, (x, 0), (x + PANEL_WIDTH, 64), (35, 35, 35), -1)
        for text, y, scale in zip(lines, (19, 39, 57), (0.52, 0.43, 0.43)):
            if text:
                cv2.putText(comparison, text, (x + 9, y), cv2.FONT_HERSHEY_SIMPLEX,
                            scale, (255, 255, 255), 1, cv2.LINE_AA)

    blur_text = "OFF" if kernel_size == 0 else f"{kernel_size}x{kernel_size}"
    status = (
        f"CAM {camera_index} | FRAME {frame.shape[1]}x{frame.shape[0]} "
        f"| PROCESS {PANEL_WIDTH}x{height} | GAUSSIAN {blur_text} "
        f"| SOBEL T:{sobel_threshold} | LAPLACIAN T:{laplacian_threshold} "
        f"| FPS:{fps:.1f}"
    )
    comparison[height:] = (35, 35, 35)
    cv2.putText(comparison, status, (10, height + 22), cv2.FONT_HERSHEY_SIMPLEX,
                0.47, (255, 255, 255), 1, cv2.LINE_AA)
    return comparison


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Phat hien bien tu webcam bang Sobel va Laplacian."
    )
    parser.add_argument(
        "--camera",
        type=int,
        default=0,
        help="Chi so webcam (mac dinh: 0)",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=640,
        help="Chieu rong frame webcam (mac dinh: 640)",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=480,
        help="Chieu cao frame webcam (mac dinh: 480)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    camera = cv2.VideoCapture(args.camera)
    if not camera.isOpened():
        camera.release()
        print(
            f"Khong mo duoc webcam co chi so {args.camera}. "
            "Hay kiem tra ket noi, quyen truy cap hoac thu --camera 1.",
            file=sys.stderr,
        )
        return 1

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)

    try:
        cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(WINDOW_NAME, PANEL_WIDTH * 3, 540)
        cv2.createTrackbar("Sobel threshold", WINDOW_NAME, 50, 255, _ignore_trackbar_event)
        cv2.createTrackbar("Laplacian threshold", WINDOW_NAME, 20, 255, _ignore_trackbar_event)
        cv2.createTrackbar("Gaussian blur (0=off)", WINDOW_NAME, 2, 10, _ignore_trackbar_event)
        previous_tick = cv2.getTickCount()
        fps = 0.0

        while True:
            success, frame = camera.read()
            if not success or frame is None:
                raise RuntimeError("Khong doc duoc frame tu webcam.")

            sobel_threshold = cv2.getTrackbarPos("Sobel threshold", WINDOW_NAME)
            laplacian_threshold = cv2.getTrackbarPos("Laplacian threshold", WINDOW_NAME)
            blur_level = cv2.getTrackbarPos("Gaussian blur (0=off)", WINDOW_NAME)
            current_tick = cv2.getTickCount()
            elapsed = (current_tick - previous_tick) / cv2.getTickFrequency()
            previous_tick = current_tick
            if elapsed > 0:
                instantaneous_fps = 1 / elapsed
                fps = instantaneous_fps if fps == 0 else 0.9 * fps + 0.1 * instantaneous_fps

            comparison = make_comparison_frame(
                frame,
                sobel_threshold,
                laplacian_threshold,
                blur_level,
                fps,
                args.camera,
            )
            cv2.imshow(WINDOW_NAME, comparison)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
    except RuntimeError as error:
        print(f"Loi: {error}", file=sys.stderr)
        return 1
    finally:
        camera.release()
        cv2.destroyAllWindows()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())