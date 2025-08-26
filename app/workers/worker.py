from fastapi import BackgroundTasks
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.models import models
from app.models.ocr_solver import solve_captcha # type: ignore


def process_task(task_id: int):
    """
    Worker job:
    1. يجيب المهمة من DB
    2. يحل الكابتشا
    3. يحدث النتيجة
    """
    db: Session = SessionLocal()
    task = db.query(models.Task).filter(models.Task.id == task_id).first()

    if not task:
        db.close()
        return

    try:
        # حل الكابتشا
        solution = solve_captcha(task.image_data)
        task.solution = solution
        task.status = "READY"
    except Exception as e:
        task.status = "ERROR"
        task.solution = str(e)

    db.add(task)
    db.commit()
    db.close()


def add_task_to_queue(background_tasks: BackgroundTasks, task_id: int):
    """
    يضيف المهمة للـ queue (background worker)
    """
    background_tasks.add_task(process_task, task_id)