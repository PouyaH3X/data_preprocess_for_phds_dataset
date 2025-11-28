import cv2
import numpy as np
import os


def center_on_square(img):
    h, w = img.shape[:2]
    m = max(h, w)

    white = np.ones((m, m, 3), dtype=np.uint8) * 255
    y = (m - h) // 2
    x = (m - w) // 2

    white[y:y+h, x:x+w] = img
    return white


def remove_lines(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 130, 255, cv2.THRESH_BINARY_INV)

    vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1))
    vertical_lines = cv2.morphologyEx(binary, cv2.MORPH_OPEN,
                                      vertical_kernel, iterations=2)

    no_vertical = cv2.subtract(binary, vertical_lines)

    kernel = np.ones((3, 3), np.uint8)
    cleaned = cv2.morphologyEx(
        no_vertical, cv2.MORPH_CLOSE, kernel, iterations=1)
    return cleaned


def preprocess_image(path: str):
    img = cv2.imread(path)
    if img is None:
        return None

    img2 = center_on_square(img)

    img2 = cv2.GaussianBlur(img2, (5, 5), 1)

    img2 = remove_lines(img2)

    img2 = cv2.cvtColor(img2, cv2.COLOR_GRAY2BGR)
    img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    _, img2 = cv2.threshold(img2, 20, 255, cv2.THRESH_BINARY)

    img2 = cv2.resize(img2, (28, 28))

    return img2


def batch_process(input_folder: str, output_folder: str):
    os.makedirs(output_folder, exist_ok=True)

    files = os.listdir(input_folder)
    for k in files:
        in_path = os.path.join(input_folder, k)
        out_path = os.path.join(output_folder, f"{k}_clean.png")

        img = preprocess_image(in_path)
        if img is not None:
            cv2.imwrite(out_path, img)
            print(f"Saved: {out_path}")
        else:
            print(f"Skipped: {in_path}")


def process_run(input_folder: str, output_folder: str):
    batch_process(input_folder, output_folder)
