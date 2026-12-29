
import os
import json
import hashlib
from datetime import datetime
from pathlib import Path

from pypdf import PdfReader
from docx import Document
from openpyxl import load_workbook


# Folder locations
DOCUMENT_FOLDER = "documents"
OUTPUT_FOLDER = "output"
REGISTRY_FILE = "index_registry.json"


# Generate SHA-256 hash for a file
def file_hash(path):
    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        sha256.update(file.read())

    return sha256.hexdigest()


# Load existing registry
def load_registry():
    if os.path.exists(REGISTRY_FILE):
        with open(REGISTRY_FILE, "r") as file:
            return json.load(file)

    return {}


# Check whether a file needs re-indexing
def needs_reindex(path, registry):
    name = os.path.basename(path)
    new_hash = file_hash(path)

    if name not in registry:
        return True

    if registry[name]["hash"] != new_hash:
        return True

    return False


# Read PDF file

def read_pdf(path):
    reader = PdfReader(path)
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        lines = text.splitlines()
        heading = "General"

        for line in lines:
            if line.strip():
                heading = line.strip()
                break

        pages.append((page_number, heading, text))

    return pages



# Read Word file

def read_docx(path):
    document = Document(path)
    pages = []
    current_heading = "General"

    for paragraph in document.paragraphs:
        if paragraph.style.name.startswith("Heading"):
            current_heading = paragraph.text

        elif paragraph.text.strip():
            pages.append((1, current_heading, paragraph.text))

    return pages


# Read Excel file

def read_xlsx(path):
    workbook = load_workbook(path, data_only=True)
    pages = []

    for page_number, sheet in enumerate(workbook.worksheets, start=1):
        rows = []

        for row in sheet.iter_rows(values_only=True):
            row_text = " ".join(
                str(cell) for cell in row if cell is not None
            )
            if row_text:
                rows.append(row_text)

        text = "\n".join(rows)

        pages.append((page_number, sheet.title, text))

    return pages



# Read different file formats
def load_file(path):
    extension = Path(path).suffix.lower()

    if extension == ".pdf":
        return read_pdf(path)

    elif extension == ".docx":
        return read_docx(path)

    elif extension == ".xlsx":
        return read_xlsx(path)

    else:
        print("Unsupported file:", path)
        return []


# Split text into chunks
def create_chunks(text, chunk_size=500):
    words = text.split()
    chunks = []

    for start in range(0, len(words), chunk_size):
        chunk = " ".join(words[start:start + chunk_size])

        if chunk:
            chunks.append(chunk)

    return chunks


# Ingest files
def ingest_files():
    registry = load_registry()

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    for filename in os.listdir(DOCUMENT_FOLDER):
        path = os.path.join(DOCUMENT_FOLDER, filename)

        if not os.path.isfile(path):
            continue

        if Path(filename).suffix.lower() not in [".pdf", ".docx", ".xlsx"]:
            continue

        current_hash = file_hash(path)

        if not needs_reindex(path, registry):
            print(filename, "unchanged -> skipped")
            continue

        if filename in registry:
            print(filename, "changed -> re-indexed")
        else:
            print(filename, "new -> indexed")

        file_data = load_file(path)
        all_chunks = []

        
        all_chunks = []
        chunk_id = 1

        for page_number, heading, text in file_data:
            chunks = create_chunks(text)

            for chunk in chunks:
                metadata = {
                    "source": filename,
                    "page": page_number,
                    "section_heading": heading,
                    "creation_date": datetime.now().strftime("%Y-%m-%d")
                }

                all_chunks.append({
                    "chunk_id": chunk_id,
                    "text": chunk,
                    "metadata": metadata
                })

                chunk_id += 1

            chunks = create_chunks(text)

            for chunk_number, chunk in enumerate(chunks, start=1):
                metadata = {
                    "source": filename,
                    "page": page_number,
                    "section_heading": "General",
                    "creation_date": datetime.now().strftime("%Y-%m-%d")
                }

                all_chunks.append({
                    "chunk_id": chunk_number,
                    "text": chunk,
                    "metadata": metadata
                })

        # Save chunks
        output_path = os.path.join(
            OUTPUT_FOLDER,
            filename + ".json"
        )

        with open(output_path, "w") as file:
            json.dump(all_chunks, file, indent=4)

        # Update registry
        registry[filename] = {
            "hash": current_hash,
            "file_name": filename,
            "pages": len(file_data),
            "created_date": registry.get(filename, {}).get(
                "created_date",
                datetime.now().strftime("%Y-%m-%d")
            ),
            "last_synced_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "chunks": len(all_chunks)
        }

        print("Total chunks:", len(all_chunks))

    # Save registry
    with open(REGISTRY_FILE, "w") as file:
        json.dump(registry, file, indent=4)

    print("\nIngestion completed!")


if __name__ == "__main__":
    ingest_files()
