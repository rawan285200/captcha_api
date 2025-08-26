from fastapi import APIRouter, File, UploadFile, Form, HTTPException, BackgroundTasks
from app.db import crud, database
import uuid, base64, os
from app.models.ocr import solve_captcha

router = APIRouter()

# Worker حقيقي (مثال: ممكن تستخدم Celery لاحقًا)
def ocr_worker(task_id: str, db: database.SessionLocal): # type: ignore
    task = db.query(database.models.Task).filter(database.models.Task.task_id == task_id).first()
    try:
        solution = solve_captcha(task.image_path)
        task.solution = solution
        task.status = "DONE"
        # خصم الرصيد بعد الحل
        user = db.query(database.models.User).filter_by(id=task.user_id).first()
        if user.balance > 0:
            user.balance -= 0.01
        db.commit()
    except:
        task.status = "ERROR"
        db.commit()

@router.post("/In_php")
async def in_php(
    background_tasks: BackgroundTasks,
    key: str = Form(...),
    method: str = Form(...),
    file: UploadFile = File(None),
    body: str = Form(None)
):
    db = database.SessionLocal()
    user = crud.get_user_by_key(db, key)
    if not user:
        raise HTTPException(status_code=400, detail="ERROR_WRONG_USER_KEY")
    if user.balance <= 0:
        raise HTTPException(status_code=400, detail="ERROR_ZERO_BALANCE")

    task_id = str(uuid.uuid4())
    image_path = None

    if method == "post" and file:
        contents = await file.read()
        if len(contents) > 1_000_000:
            raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")
        image_path = f"./tmp/{task_id}.png"
        os.makedirs("./tmp", exist_ok=True)
        with open(image_path, "wb") as f:
            f.write(contents)
    elif method == "base64" and body:
        try:
            contents = base64.b64decode(body)
            if len(contents) > 1_000_000:
                raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")
            image_path = f"./tmp/{task_id}.png"
            os.makedirs("./tmp", exist_ok=True)
            with open(image_path, "wb") as f:
                f.write(contents)
        except:
            raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")
    else:
        raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")

    crud.create_task(db, task_id=task_id, user_id=user.id, image_path=image_path)

    # إضافة المهمة للـ worker
    background_tasks.add_task(ocr_worker, task_id, db)

    return f"OK|{task_id}"