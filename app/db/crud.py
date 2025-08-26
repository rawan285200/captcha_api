from sqlalchemy.orm import Session
from app.models.models import User, Task  # استدعاء صحيح للـ classes

def create_user(db: Session, api_key: str):
    user = User(api_key=api_key)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_key(db: Session, api_key: str):
    return db.query(User).filter(User.api_key == api_key).first()

def create_task(db: Session, task_id: str, user_id: int, image_path=None, image_base64=None):
    task = Task(
        task_id=task_id,
        user_id=user_id,
        image_path=image_path,
        image_base64=image_base64
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def update_task_solution(db: Session, task: Task, solution: str, status="DONE"):
    task.solution = solution
    task.status = status
    db.commit()
    db.refresh(task)
    return task