# Task 1 - Multi-Source Ingestion

## Objective
Build a RAG ingestion pipeline that supports multiple document sources, including PDF policy documents and CSV data exports.

## Features
- Ingest 3 PDF policy documents.
- Ingest 2 CSV data exports.
- Extract PDF text using PyMuPDF.
- Convert CSV rows into text chunks using Pandas.
- Add metadata to every chunk.
- Generate SHA-256 hashes for files.
- Skip unchanged files using incremental hashing.
- Save extracted chunks as JSON files.
- Print separate PDF and CSV ingestion summaries.

## Technologies Used
- Python
- PyMuPDF
- Pandas
- JSON
- SHA-256 Hashing

## Expected Results

| Source | Files | Chunks |
|---|---:|---:|
| PDF | 3 | 180 |
| CSV | 2 | 420 |
| Total | 5 | 600 |

Second run:
- Skipped unchanged files: 5

## How to Run

Install dependencies:

```bash
pip install pymupdf pandas
```

Generate sample documents:

```bash
python create_samples.py
```

Run ingestion:

```bash
python main.py
```

## Output
The generated chunks are saved as JSON files inside the output folder.

The index registry stores file hashes and ingestion information to support incremental updates.

## Conclusion
Successfully implemented a multi-source ingestion pipeline supporting PDF and CSV documents with metadata, chunking, and incremental SHA-256 hashing.
