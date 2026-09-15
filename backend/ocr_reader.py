import os
import pytesseract
from PIL import Image

# Tesseract installation path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text(image_path):

    # Screenshot nahi mila
    if image_path is None:
        print("OCR: No image received")
        return ""

    # File exist nahi karti
    if not os.path.exists(image_path):
        print("OCR: Image file not found")
        return ""

    try:

        image = Image.open(image_path)

        text = pytesseract.image_to_string(image)

        return text

    except Exception as e:

        print("OCR Error:", e)
        return ""