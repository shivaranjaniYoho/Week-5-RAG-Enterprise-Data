
import os
import time
import json
from pathlib import Path

import pymupdf
from docx import Document
import pandas as pd
from bs4 import BeautifulSoup
from pptx import Presentation


def load_document(path):
    path = Path(path)
    extension = path.suffix.lower()

    supported_extensions = [
        ".pdf", ".docx", ".xlsx", ".html", ".htm", ".pptx"
    ]

    if extension not in supported_extensions:
        raise ValueError(
            f"Unsupported file type: {extension}. "
            "Supported types: pdf, docx, xlsx, html, pptx"
        )

    results = []

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    # PDF parsing
    if extension == ".pdf":
        pdf = pymupdf.open(path)

        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()

            if text:
                results.append({
                    "text": text,
                    "source": path.name,
                    "page_or_section": f"Page {page_number}"
                })

        pdf.close()

    # DOCX parsing
    elif extension == ".docx":
        doc = Document(path)

        for number, paragraph in enumerate(doc.paragraphs, start=1):
            text = paragraph.text.strip()

            if text:
                results.append({
                    "text": text,
                    "source": path.name,
                    "page_or_section": f"Paragraph {number}"
                })

        for table_number, table in enumerate(doc.tables, start=1):
            for row_number, row in enumerate(table.rows, start=1):
                values = []

                for cell in row.cells:
                    value = cell.text.strip()
                    if value:
                        values.append(value)

                if values:
                    results.append({
                        "text": ", ".join(values),
                        "source": path.name,
                        "page_or_section": (
                            f"Table {table_number}, Row {row_number}"
                        )
                    })

    # Excel parsing
    elif extension == ".xlsx":
        sheets = pd.read_excel(path, sheet_name=None)

        for sheet_name, dataframe in sheets.items():
            dataframe = dataframe.fillna("")

            for row_number, (_, row) in enumerate(
                dataframe.iterrows(), start=1
            ):
                values = []

                for column in dataframe.columns:
                    value = row[column]

                    if isinstance(value, str):
                        value = value.strip()

                    if value != "":
                        values.append(f"{column}: {value}")

                if values:
                    results.append({
                        "text": ", ".join(values),
                        "source": path.name,
                        "page_or_section": (
                            f"Sheet {sheet_name}, Row {row_number}"
                        )
                    })

    # HTML parsing
    elif extension in [".html", ".htm"]:
        with open(path, "r", encoding="utf-8") as file:
            html_content = file.read()

        soup = BeautifulSoup(html_content, "html.parser")

        for element in soup([
            "nav", "script", "style", "footer", "header"
        ]):
            element.decompose()

        text = soup.get_text(separator="\n", strip=True)

        if text:
            results.append({
                "text": text,
                "source": path.name,
                "page_or_section": "HTML Page"
            })

    # Bonus: PowerPoint parsing
    elif extension == ".pptx":
        presentation = Presentation(path)

        for slide_number, slide in enumerate(
            presentation.slides, start=1
        ):
            slide_text = []

            for shape in slide.shapes:
                if shape.has_text_frame:
                    text = shape.text.strip()

                    if text:
                        slide_text.append(text)

            if slide_text:
                results.append({
                    "text": "\n".join(slide_text),
                    "source": path.name,
                    "page_or_section": f"Slide {slide_number}"
                })

    return results


# Test all sample documents
files = [
    "documents/company_policy.pdf",
    "documents/employee_data.docx",
    "documents/employee_data.xlsx",
    "documents/python_about.html",
    "documents/sample_presentation.pptx"
]

summary = []
all_results = {}

print("\n----- UNIFIED DOCUMENT LOADER -----")

for file_path in files:
    start_time = time.time()

    items = load_document(file_path)

    end_time = time.time()
    extraction_time = end_time - start_time

    file_type = Path(file_path).suffix.upper()
    item_count = len(items)

    summary.append({
        "File type": file_type,
        "Items extracted": item_count,
        "Time (seconds)": round(extraction_time, 4)
    })

    all_results[Path(file_path).name] = items

    print(f"\nFile: {file_path}")
    print("File type:", file_type)
    print("Items extracted:", item_count)
    print(f"Time: {extraction_time:.4f} seconds")

    if items:
        print("Sample:", items[0]["text"][:250])

os.makedirs("output", exist_ok=True)

with open(
    "output/loader_results.json", "w", encoding="utf-8"
) as file:
    json.dump(all_results, file, indent=4, ensure_ascii=False)

summary_df = pd.DataFrame(summary)
summary_df.to_csv("output/extraction_summary.csv", index=False)

print("\n----- EXTRACTION SUMMARY -----")
print(summary_df.to_string(index=False))

print("\nResults saved successfully!")

print("\n----- UNSUPPORTED FILE TEST -----")

try:
    load_document("documents/sample.txt")
except ValueError as error:
    print(error)
