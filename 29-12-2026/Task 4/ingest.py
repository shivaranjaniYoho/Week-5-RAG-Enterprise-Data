
import os
import sqlite3
from datetime import datetime, timezone

import chromadb
from pypdf import PdfReader

DOCUMENTS = {
    "hr_policy.pdf": "hr",
    "employee_policy.pdf": "all"
}

client = chromadb.PersistentClient(path="data/chroma_db")
collection = client.get_or_create_collection(name="company_documents")

# Store document synchronization times
connection = sqlite3.connect("data/sync.db")

connection.execute("""
CREATE TABLE IF NOT EXISTS document_sync (
    document_name TEXT PRIMARY KEY,
    last_synced_at TEXT
)
""")

for filename, role in DOCUMENTS.items():

    file_path = os.path.join("documents", filename)

    if not os.path.exists(file_path):
        print(f"File not found: {filename}")
        continue

    reader = PdfReader(file_path)

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""
        text = text.strip()

        if not text:
            continue

        # Split page text into chunks of 500 characters
        chunks = [
            text[i:i + 500]
            for i in range(0, len(text), 500)
        ]

        for chunk_number, chunk in enumerate(chunks):

            chunk_id = f"{filename}_page_{page_number}_chunk_{chunk_number}"

            collection.upsert(
                ids=[chunk_id],
                documents=[chunk],
                metadatas=[{
                    "source": filename,
                    "page": page_number,
                    "allowed_roles": role
                }]
            )

    # Record the latest synchronization time
    sync_time = datetime.now(timezone.utc).isoformat()

    connection.execute("""
        INSERT OR REPLACE INTO document_sync
        (document_name, last_synced_at)
        VALUES (?, ?)
    """, (filename, sync_time))

    connection.commit()

    print(f"Indexed: {filename} | Allowed role: {role}")

connection.close()

print("Document ingestion completed.")
