
import pymupdf as fitz
import json
import os
import time

# PDF file location
pdf_path = "documents/company_policy.pdf"

# Folder to save JSON files
output_folder = "output"

os.makedirs(output_folder, exist_ok=True)

# Open PDF document
pdf_document = fitz.open(pdf_path)

print("Total Pages:", len(pdf_document))

all_headings = []

# Extract information page by page
for page_number, page in enumerate(pdf_document, start=1):

    start_time = time.time()

    # Extract complete text
    page_text = page.get_text("text")

    # Extract layout blocks
    blocks = page.get_text("blocks")

    # Print first 3 blocks of page 1
    if page_number == 1:
        print("\nFirst 3 blocks of Page 1:")
        for block in blocks[:3]:
            print(block)

    # Extract headings using font size
    page_headings = []

    page_data = page.get_text("dict")

    for block in page_data["blocks"]:
        if "lines" in block:
            for line in block["lines"]:
                for span in line["spans"]:

                    # Larger font size indicates a heading
                    if span["size"] >= 16:
                        heading = span["text"].strip()

                        if heading:
                            page_headings.append(heading)
                            all_headings.append((heading, page_number))

    # Calculate extraction time
    end_time = time.time()
    extraction_time = end_time - start_time

    # Prepare page information
    page_info = {
        "source": os.path.basename(pdf_path),
        "page": page_number,
        "text": page_text,
        "headings": page_headings
    }

    # Save each page as a JSON file
    json_path = os.path.join(
        output_folder,
        f"page_{page_number}.json"
    )

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(page_info, file, indent=4, ensure_ascii=False)

    print(f"Page {page_number}: {extraction_time:.4f} seconds")
    
# Final output
print("\nTotal Pages:", len(pdf_document))

print("\nHeadings:")
print(all_headings)

pdf_document.close()
