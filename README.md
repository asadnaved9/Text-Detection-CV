# Text Detection with EasyOCR

A Python-based text detection and extraction tool that utilizes the **EasyOCR** library to identify text in images. It automatically draws bounding boxes around detected text and provides confidence scores.

## 🚀 Features
- **Accurate Detection**: Powered by EasyOCR (supporting 80+ languages).
- **Visualization**: Automatically draws green bounding boxes and labels on detected text.
- **Results Export**: Saves processed images to a `results/` folder for easy sharing.
- **Confidence Thresholding**: Filters out low-confidence detections (default: 0.25).

---

## 🛠️ Installation

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Set Up Virtual Environment (Recommended)
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 📖 Usage

Place your images in the `data/` folder, then run the main script:

```bash
python main.py
```

### Configuration
By default, the script processes `data/test2.png`. You can change the target image in `main.py` by modifying the `image_name` variable:
```python
image_name = 'test1.png'  # Example: Change to another file in data/
```

---

## 🖼️ Sample Results

Below are examples of what the script produces. Results are saved in the `results/` directory.

| Original Image | Detected Text Result |
| :---: | :---: |
| ![Original](data/test2.png) | ![Result](results/result_test2.png) |

---

## 📦 Project Structure
- `main.py`: The entry point script.
- `data/`: Folder containing input images.
- `results/`: Folder where processed images are saved.
- `requirements.txt`: List of required Python packages.
- `venv/`: Your local Python environment.

---

## 📝 License
This project is for educational purposes. EasyOCR is licensed under the Apache License 2.0.
