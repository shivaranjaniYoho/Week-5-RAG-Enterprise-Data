from fastapi import FastAPI, UploadFile, File, HTTPException
from celery.result import AsyncResult
from pathlib import Path
from celery_app import celery_app
from tasks import ingest_document
import shutil

app = FastAPI(title="Async Document Ingestion API")

DOCUMENT_FOLDER = Path("documents")
DOCUMENT_FOLDER.mkdir(exist_ok=True)


@app.post("/ingest", status_code=202)
async def ingest(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    file_path = DOCUMENT_FOLDER / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    task = ingest_document.delay(str(file_path.resolve()))

    return {
        "message": "Document queued successfully",
        "task_id": task.id,
        "status": "PENDING"
    }


@app.get("/ingest/{task_id}")
def get_ingestion_status(task_id: str):

    task_result = AsyncResult(task_id, app=celery_app)

    response = {
        "task_id": task_id,
        "status": task_result.status
    }

    if task_result.successful():
        response["result"] = task_result.result

    elif task_result.failed():
        response["error"] = str(task_result.result)

    return response