from celery_app import celery_app
from pathlib import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="./output/chroma_db")

collection = client.get_or_create_collection(
    name="documents"
)


@celery_app.task(bind=True, max_retries=3)
def ingest_document(self, file_path):

    try:
        reader = PdfReader(file_path)

        text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""
            text += page_text + "\n"

        if not text.strip():
            raise ValueError("No readable text found in PDF")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=512,
            chunk_overlap=50
        )

        chunks = splitter.split_text(text)

        embeddings = model.encode(chunks).tolist()

        collection.add(
            documents=chunks,
            embeddings=embeddings,
            ids=[
                f"{Path(file_path).stem}_{i}"
                for i in range(len(chunks))
            ],
            metadatas=[
                {"source": Path(file_path).name}
                for _ in chunks
            ]
        )

        return {
            "status": "completed",
            "file": Path(file_path).name,
            "chunks": len(chunks)
        }

    except Exception as exc:
        raise self.retry(
            exc=exc,
            countdown=2 ** self.request.retries
        )