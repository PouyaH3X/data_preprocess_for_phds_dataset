import cv2
import numpy as np
import os


def cropper(input_path: str, index_of_file: str, output_folder="output", pad=5, min_size=8):
    os.makedirs(output_folder, exist_ok=True)

    img = cv2.imread(input_path)
    if img is None:
        print(f"[ERROR] Cannot read file: {input_path}")
        return 0

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(gray, 40, 150)

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))
    dil = cv2.dilate(edges, kernel, iterations=1)

    cnts, _ = cv2.findContours(dil, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    cnts = sorted(cnts, key=lambda c: (
        cv2.boundingRect(c)[1], cv2.boundingRect(c)[0]))

    saved = 0
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)

        if w < min_size or h < min_size:
            continue

        x1 = max(x - pad, 0)
        y1 = max(y - pad, 0)
        x2 = min(x + w + pad, img.shape[1])
        y2 = min(y + h + pad, img.shape[0])

        crop = img[y1:y2, x1:x2]

        if crop.size == 0:
            continue

        out_path = f"{output_folder}/char_{index_of_file}_{saved}.png"
        cv2.imwrite(out_path, crop)
        saved += 1

    print(f"[INFO] Saved {saved} characters from file {index_of_file}.")
    return saved
