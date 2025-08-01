from celery import Celery
from config import get_settings
from user.application.send_welcome_email_task import SendWelcomeEmailTask

settings = get_settings()

celery = Celery(
    "crud_practice",
    broker=settings.celery_broker_url,
    backend=settings.celery_backend_url,
    broker_connection_retry_on_startup=True
)

celery.conf.include = ["example.ch10_02.celery_task"]
celery.register_task(SendWelcomeEmailTask())

print("CELERY_BACKEND_URL:", settings.celery_backend_url)
