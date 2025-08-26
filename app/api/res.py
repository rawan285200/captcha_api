from fastapi import APIRouter, HTTPException, Query
from app.db import crud, database

router = APIRouter()

@router.get("/res.php")
def res_php(key: str = Query(...), id: str = Query(None), action: str = Query(None)):
    db = database.SessionLocal()
    user = crud.get_user_by_key(db, key)
    if not user:
        raise HTTPException(status_code=400, detail="ERROR_WRONG_USER_KEY")

    if action == "getbalance":
        return user.balance

    if id:
        task = db.query(database.models.Task).filter_by(task_id=id, user_id=user.id).first()
        if not task:
            raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")
        if task.status == "PENDING":
            return "CAPCHA_NOT_READY"
        elif task.status == "DONE":
            return f"OK|{task.solution}"
        else:
            return "ERROR_CAPTCHA_UNSOLVABLE"

    raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")