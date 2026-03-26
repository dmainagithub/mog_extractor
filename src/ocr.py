from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_image(image_path):
    img = Image.open(image_path)

    # Convert to grayscale (VERY important)
    img = img.convert('L')

    # Improve contrast
    img = img.point(lambda x: 0 if x < 140 else 255)

    text = pytesseract.image_to_string(img, config='--psm 6')

    return text

# -----------------------------------------------------------------------------

# # Second option that worked but with poor output
# from PIL import Image
# import pytesseract

# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# def extract_text_from_image(image_path):
#     img = Image.open(image_path)
#     text = pytesseract.image_to_string(img)
#     return text

# -----------------------------------------------------------------------------

# Original 1
# from paddleocr import PaddleOCR

# ocr_model = PaddleOCR(use_angle_cls=True, lang='en')

# def extract_text_from_image(image_path):
#     result = ocr_model.ocr(image_path)

#     extracted_text = []
#     for line in result[0]:
#         extracted_text.append(line[1][0])

#     return " ".join(extracted_text)

