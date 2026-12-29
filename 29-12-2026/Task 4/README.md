# Task 4 – Freshness and Access Control

## Objective
This task implements document freshness checking and role-based access control in a RAG system.

## Features

### 1. Document Freshness
- Stores `last_synced_at` for each document in SQLite.
- Checks whether documents are older than 24 hours.
- Automatically refreshes stale documents.
- Uses Celery Beat to schedule a freshness check every hour.

### 2. Role-Based Access Control
- Stores `allowed_roles` in every document chunk's metadata.
- Employee users can access documents marked `all`.
- HR users can access documents marked `hr` and `all`.
- Retrieval filters documents based on the logged-in user's role.

### 3. Access Control Testing
- Employee asks about the salary revision policy: `I don't know`.
- HR asks the same question: receives the salary revision answer with its source page.

### 4. Security Explanation
Access control is applied during retrieval so unauthorized document chunks are never passed to the language model.

## Technologies Used
- Python
- ChromaDB
- SQLite
- Celery
- Redis
- PyPDF
- Sentence Transformers

## How to Run

1. Activate the virtual environment.
2. Run `python ingest.py` to index the documents.
3. Run `python role_retrieval.py` to test role-based retrieval.
4. Run `python refresh.py` to check document freshness.
5. Start Redis, Celery Worker, and Celery Beat for scheduled refresh checks.

## Result
Document freshness checking, scheduled refresh, and role-based retrieval were implemented and tested successfully.