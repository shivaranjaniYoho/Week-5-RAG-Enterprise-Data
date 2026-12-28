
import pymupdf
import easyocr
import json
import os
import time

pdf_path = "documents/scanned_policy.pdf"

os.makedirs("output", exist_ok=True)

# Load EasyOCR English reader
reader = easyocr.Reader(['en'], gpu=False)


def extract_text(pdf):

    document = pymupdf.open(pdf)

    results = []

    for page_number, page in enumerate(document, start=1):

        start_time = time.time()

        # Try normal PDF text extraction
        normal_text = page.get_text("text").strip()

        # If text is less than 20 characters, use OCR
        if len(normal_text) < 20:

            print(f"Page {page_number}: Using OCR")

            # Convert PDF page to image
            pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2))

            image_path = f"output/temp_page_{page_number}.png"
            pix.save(image_path)

            # Extract text using EasyOCR
            ocr_result = reader.readtext(
                image_path,
                detail=0
            )

            extracted_text = " ".join(ocr_result)

            method = "OCR"

        else:

            extracted_text = normal_text
            method = "Normal Extraction"

        end_time = time.time()

        extraction_time = end_time - start_time

        page_info = {
            "source": os.path.basename(pdf),
            "page": page_number,
            "method": method,
            "text": extracted_text,
            "time": round(extraction_time, 4)
        }

        results.append(page_info)

        print(f"Page {page_number}: {method}")
        print(f"Time: {extraction_time:.4f} seconds")
        print("Extracted Text:", extracted_text)
        print("-" * 40)

    document.close()

    return results


# Run extraction
results = extract_text(pdf_path)

# Save output as JSON
with open("output/extracted_text.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)


print("\nExtraction completed successfully!")
print("Total pages:", len(results))


# Compare normal extraction and OCR on page 1

document = pymupdf.open(pdf_path)

normal_text = document[0].get_text("text").strip()

document.close()

original_text = """
Leave Policy Employees can apply for casual leave, sick leave
and earned leave. Leave requests should be submitted to the
reporting manager for approval. Employees should inform their
manager before taking leave.
"""

ocr_text = results[0]["text"]


# Compare words
import re

original_words = re.findall(r'\b\w+\b', original_text.lower())
ocr_words = re.findall(r'\b\w+\b', ocr_text.lower())

matched_words = sum(
    1 for word in original_words if word in ocr_words
)

accuracy = (matched_words / len(original_words)) * 100

print("\n----- TEXT COMPARISON -----")

print("\nNormal Extraction:")
print(normal_text if normal_text else "No text found")

print("\nOCR Extraction:")
print(ocr_text)

print("\nOriginal Text:")
print(original_text)

print("\nWord Match Accuracy:")
print(f"{accuracy:.2f}%")


comparison = {
    "page": 1,
    "normal_extraction": normal_text,
    "ocr_extraction": ocr_text,
    "matched_words": matched_words,
    "total_words": len(original_words),
    "accuracy": round(accuracy, 2)
}

with open("output/comparison.json", "w", encoding="utf-8") as file:
    json.dump(comparison, file, indent=4)

print("\nComparison saved successfully!")
