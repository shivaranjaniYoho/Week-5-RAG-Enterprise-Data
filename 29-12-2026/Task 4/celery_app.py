
import sys
from pathlib import Path
from celery import Celery

# Add the Task 4 folder to Python's import path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

app = Celery(
    "document_refresh",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

app.conf.beat_schedule = {
    "check-documents-every-hour": {
        "task": "celery_app.refresh_documents",
        "schedule": 3600.0,
    }
}

app.conf.timezone = "Asia/Kolkata"


@app.task(name="celery_app.refresh_documents")
def refresh_documents():
    from refresh import refresh_stale_documents

    print("Checking document freshness...")
    refresh_stale_documents()
