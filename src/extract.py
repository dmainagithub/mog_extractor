from src.ocr import extract_text_from_image
from src.llm import call_llm
from src.utils import clean_text, parse_json
from src.validate import validate_data

def process_image(image_path):
    print(f"Processing: {image_path}")

    # Step 1: OCR
    raw_text = extract_text_from_image(image_path)
    print("\n--- OCR OUTPUT ---")
    print(raw_text)

    # Step 2: Clean text
    cleaned = clean_text(raw_text)

    # Step 3: LLM extraction
    llm_output = call_llm(cleaned)
    print("\n--- LLM OUTPUT ---")
    print(llm_output)

    # Step 4: Parse JSON
    data = parse_json(llm_output)
    print("\n--- PARSED DATA ---")
    print(data)

    if data:
        data = validate_data(data)

    return data