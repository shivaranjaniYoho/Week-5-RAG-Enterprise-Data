# Task 2 - Async Document Processing with Celery

## Overview

This project demonstrates asynchronous PDF document processing using FastAPI, Celery, Redis, and ChromaDB.

The API accepts PDF uploads and sends document processing tasks to a Celery worker. The API responds immediately without waiting for the document processing to finish.

## Technologies Used

- Python
- FastAPI
- Celery
- Redis
- ChromaDB
- Sentence Transformers
- PyPDF
- LangChain Text Splitters

## Features

- Upload PDF documents using FastAPI.
- Process documents in the background using Celery.
- Use Redis as the message broker and result backend.
- Extract text from PDF documents.
- Split text into chunks of 512 characters with 50-character overlap.
- Generate embeddings using the all-MiniLM-L6-v2 model.
- Store document chunks and embeddings in ChromaDB.
- Check task status using a task ID.
- Retry failed tasks automatically with exponential backoff.

## API Endpoints

### POST /ingest

Uploads a PDF and queues the ingestion task.

Returns HTTP 202 with a task ID.

### GET /ingest/{task_id}

Checks the background task status.

Possible statuses:

- PENDING
- STARTED
- SUCCESS
- FAILURE

## Testing Results

| Test | Result |
|---|---|
| PDF upload | Successful |
| Celery task registration | Successful |
| Redis connection | Successful |
| Small PDF ingestion | SUCCESS |
| 100-page PDF ingestion | SUCCESS |
| ChromaDB storage | Verified |
| API responsiveness | Verified |

### Sample Results

Small PDF:
- File: sample_manual.pdf
- Chunks: 1
- Status: SUCCESS

Large PDF:
- File: large_manual.pdf
- Pages: 100
- Chunks: 50
- Status: SUCCESS

## How to Run

1. Start Redis in Ubuntu WSL:

   `sudo service redis-server start`

2. Activate