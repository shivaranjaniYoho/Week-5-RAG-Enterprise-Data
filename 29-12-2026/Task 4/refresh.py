
import os
import sqlite3
from datetime import datetime, timezone, timedelta

import chromadb
from pypdf import PdfReader

DOCUMENTS = {
    "hr_policy.pdf": "hr",
    "employee_policy.pdf": "all"
}

def refresh_stale_documents():

    connection = sqlite3.connect("data/sync.db")

    client = chromadb.PersistentClient(path="data/chroma_db")
    collection = client.get_collection(name="company_documents")

    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)

    for filename, role in DOCUMENTS.items():

        result = connection.execute(
            "SELECT last_synced_at FROM document_sync WHERE document_name = ?",
            (filename,)
        ).fetchone()

        if result is None:
            print(f"Sync record missing: {filename}")
            continue

        last_synced = datetime.fromisoformat(result[0])

        if last_synced >= cutoff:
            print(f"Still fresh: {filename}")
            continue

        print(f"Refreshing stale document: {filename}")

        file_path = os.path.join("documents", filename)
        reader = PdfReader(file_path)

        # Remove old chunks for this document
        collection.delete(where={"source": filename})

        for page_number, page in enumerate(reader.pages, start=1):

            text = (page.extract_text() or "").strip()

            if not text:
                continue

            chunks = [
                text[i:i + 500]
                for i in range(0, len(text), 500)
            ]

            for chunk_number, chunk in enumerate(chunks):

                chunk_id = (
                    f"{filename}_page_{page_number}_chunk_{chunk_number}"
                )

                collection.upsert(
                    ids=[chunk_id],
                    documents=[chunk],
                    metadatas=[{
                        "source": filename,
                        "page": page_number,
                        "allowed_roles": role
                    }]
                )

        sync_time = datetime.now(timezone.utc).isoformat()

        connection.execute(
            """
            UPDATE document_sync
            SET last_synced_at = ?
            WHERE document_name = ?
            """,
            (sync_time, filename)
        )

        connection.commit()

        print(f"Successfully refreshed: {filename}")

    connection.close()


if __name__ == "__main__":
    refresh_stale_documents()
