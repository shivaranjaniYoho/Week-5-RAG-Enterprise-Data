from celery import Celery

celery_app = Celery(
    "document_ingestion",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
    include=["tasks"]
)

celery_app.conf.update(
    task_track_started=True,
    result_expires=3600
)