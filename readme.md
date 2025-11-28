# Automatic Cropping & Preprocessing Pipeline

## Overview
This project provides a complete image-processing pipeline designed for datasets that contain handwritten or printed characters.  
The system automatically:

1. Crops individual characters from raw input images  
2. Preprocesses each cropped character to generate clean, normalized, machine-learning-ready images  

The pipeline is optimized for OCR, digit recognition, and dataset preparation tasks.

---

## Project Structure

### **1. auto_cropper.py**
Automatically detects and extracts individual characters from an input image.

**Main steps:**
- Convert to grayscale
- Apply Canny edge detection
- Dilate edges to connect character strokes
- Detect contours
- Sort contours (top-to-bottom, left-to-right)
- Crop each detected character
- Save each character as a separate image

Output example:
char_0_0.png
char_0_1.png
char_1_0.png
...

yaml
Copy code

---

### **2. data_preprocess.py**
Preprocesses each cropped character to prepare it for machine learning models.

**Key operations:**
- Center the character inside a white square canvas
- Remove vertical lines (optional)
- Apply Gaussian blur
- Convert to grayscale
- Apply binary thresholding
- Resize to 28×28 pixels
- Save the processed output

The result is a clean, normalized dataset similar to MNIST.

---

### **3. run_pipeline.py**
This script connects everything together and executes the complete workflow:

Raw Images → Cropping → Preprocessing → Final Clean Dataset

markdown
Copy code

**Stage 1 – Cropping**
- Reads all files from the input folder
- Passes each image to `cropper()`
- Saves individual characters into `Cropped/`

**Stage 2 – Preprocessing**
- Reads all cropped characters from `Cropped/`
- Applies preprocessing from `data_preprocess.py`
- Saves final images into `Processed/`

---

## How to Use

### **1. Prepare input folder**
Place your raw images inside:

RawData/

markdown
Copy code

### **2. Run the pipeline**
python run_pipeline.py

yaml
Copy code

### **3. Output folders**
- `Cropped/` → automatically extracted character crops  
- `Processed/` → final cleaned and normalized 28×28 images  

---

## Requirements

- Python 3.8+
- OpenCV
- NumPy

Install dependencies using:

```bash
pip install opencv-python numpy