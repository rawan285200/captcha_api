import base64
from fastapi import APIRouter, UploadFile, File, Form, BackgroundTasks, Depends, Response, Query
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models import models
from app.workers.worker import add_task_to_queue

router = APIRouter()


# Dependency للـ DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/in.php")
async def create_task(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(None),
    body_base64: str = Form(None),
    db: Session = Depends(get_db),
):
    """
    1. يستقبل صورة كـ File أو Base64
    2. يسجّلها في DB
    3. يضيفها للـ Worker Queue
    4. يرجع task_id
    """

    if not file and not body_base64:
        return Response("ERROR_NO_IMAGE", media_type="text/plain")

    if file:
        image_data = await file.read()
        image_data = base64.b64encode(image_data).decode("utf-8")
    else:
        image_data = body_base64

    # إنشاء مهمة جديدة
    task = models.Task(image_data=image_data, status="PENDING")
    db.add(task)
    db.commit()
    db.refresh(task)

    # إضافة للـ Worker
    add_task_to_queue(background_tasks, task.id)

    return Response(f"OK|{task.id}", media_type="text/plain")


@router.get("/res.php")
def get_result(
    id: int | None = Query(default=None),
    action: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    """
    - لو action=getbalance → يرجّع الرصيد (مبدئيًا 0.00)
    - لو id موجود → يرجّع حالة المهمة أو النتيجة
    """

    # balance placeholder
    if action == "getbalance":
        return Response("0.00", media_type="text/plain")

    if id is None:
        return Response("ERROR_BAD_INPUT_DATA", media_type="text/plain")

    task = db.query(models.Task).filter(models.Task.id == id).first()
    if not task:
        return Response("ERROR_BAD_INPUT_DATA", media_type="text/plain")

    if task.status == "PENDING":
        return Response("CAPCHA_NOT_READY", media_type="text/plain")
    if task.status == "READY" and task.solution:
        return Response(f"OK|{task.solution}", media_type="text/plain")
    if task.status == "ERROR":
        return Response("ERROR_CAPTCHA_UNSOLVABLE", media_type="text/plain")

    return Response("ERROR_SERVER_ERROR", media_type="text/plain")