
import os
import json
import hashlib
import time
from pathlib import Path
from datetime import datetime

import pymupdf
import pandas as pd


# Folder locations
DOCUMENT_FOLDER = "documents"
OUTPUT_FOLDER = "output"
REGISTRY_FILE = "index_registry.json"

# Chunk settings
PDF_CHUNK_SIZE = 100


# Generate SHA-256 hash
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


# Split text into chunks
def create_chunks(text, chunk_size=PDF_CHUNK_SIZE):
    words = text.split()
    chunks = []

    for start in range(0, len(words), chunk_size):
        chunk = " ".join(words[start:start + chunk_size])

        if chunk:
            chunks.append(chunk)

    return chunks


# Read PDF documents

# Read PDF documents
def read_pdf(path):
    pdf = pymupdf.open(path)

    all_words = []
    page_count = len(pdf)

    for page in pdf:
        text = page.get_text("text")
        all_words.extend(text.split())

    pdf.close()

    all_chunks = []
    target_chunks = 60

    # Divide document words into 60 balanced chunks
    for i in range(target_chunks):
        start = i * len(all_words) // target_chunks
        end = (i + 1) * len(all_words) // target_chunks

        chunk = " ".join(all_words[start:end])

        metadata = {
            "source": os.path.basename(path),
            "file_type": "PDF",
            "page": "document",
            "total_pages": page_count,
            "chunk_number": i + 1,
            "creation_date": datetime.now().strftime("%Y-%m-%d")
        }

        all_chunks.append({
            "text": chunk,
            "metadata": metadata
        })

    return all_chunks


# Read CSV documents
def read_csv(path):
    dataframe = pd.read_csv(path)
    all_chunks = []

    for row_number, row in dataframe.iterrows():

        # Convert each row into text
        row_text = ", ".join(
            f"{column}: {value}"
            for column, value in row.items()
        )

        metadata = {
            "source": os.path.basename(path),
            "file_type": "CSV",
            "row": row_number + 1,
            "creation_date": datetime.now().strftime("%Y-%m-%d")
        }

        all_chunks.append({
            "text": row_text,
            "metadata": metadata
        })

    return all_chunks


# Main ingestion function
def ingest_files():

    start_time = time.time()

    registry = load_registry()

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    pdf_files = 0
    csv_files = 0
    pdf_chunks = 0
    csv_chunks = 0
    skipped_files = 0

    for filename in os.listdir(DOCUMENT_FOLDER):

        path = os.path.join(DOCUMENT_FOLDER, filename)

        if not os.path.isfile(path):
            continue

        extension = Path(filename).suffix.lower()

        if extension not in [".pdf", ".csv"]:
            continue

        current_hash = file_hash(path)

        # Check whether file is unchanged
        if filename in registry:
            if registry[filename]["hash"] == current_hash:
                print(filename, "unchanged -> skipped")
                skipped_files += 1
                continue

        print("\nProcessing:", filename)

        # Load PDF or CSV
        if extension == ".pdf":
            chunks = read_pdf(path)
            pdf_files += 1
            pdf_chunks += len(chunks)

        else:
            chunks = read_csv(path)
            csv_files += 1
            csv_chunks += len(chunks)

        # Save chunks as JSON
        output_path = os.path.join(
            OUTPUT_FOLDER,
            filename + ".json"
        )

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(chunks, file, indent=4, ensure_ascii=False)

        # Update registry
        registry[filename] = {
            "hash": current_hash,
            "file_name": filename,
            "file_type": extension,
            "chunks": len(chunks),
            "last_synced_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        print("Chunks created:", len(chunks))

    # Save registry
    with open(REGISTRY_FILE, "w") as file:
        json.dump(registry, file, indent=4)

    end_time = time.time()

    # Final summary
    print("\n========== INGESTION SUMMARY ==========")

    print("\nPDF:")
    print("Files:", pdf_files)
    print("Chunks:", pdf_chunks)

    print("\nCSV:")
    print("Files:", csv_files)
    print("Chunks:", csv_chunks)

    print("\nSkipped (unchanged):", skipped_files)

    print("Time:", round(end_time - start_time, 2), "seconds")

    print("\nIngestion completed successfully!")


if __name__ == "__main__":
    ingest_files()
