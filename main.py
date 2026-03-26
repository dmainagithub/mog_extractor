import os
import pandas as pd
from src.extract import process_image

IMAGE_FOLDER = "data/raw_images"
OUTPUT_FILE = "data/outputs/extracted_data.csv"

def main():
    all_data = []

    for file in os.listdir(IMAGE_FOLDER):
        if file.lower().endswith((".jpg", ".png", ".jpeg")):
            path = os.path.join(IMAGE_FOLDER, file)

            result = process_image(path)

            if result:
                all_data.append(result)

    df = pd.DataFrame(all_data)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Saved results to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()