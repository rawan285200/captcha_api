from fastapi import APIRouter, File, UploadFile, Form, HTTPException
from app.db import crud, database
import uuid, base64, os
from app.models.ocr import solve_captcha  # النموذج الحقيقي

router = APIRouter()

@router.post("/solve.php")
async def solve_php(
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

    image_path_local = None

    if method == "post" and file:
        contents = await file.read()
        if len(contents) > 1_000_000:
            raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")
        image_path_local = f"./tmp/{str(uuid.uuid4())}.png"
        os.makedirs("./tmp", exist_ok=True)
        with open(image_path_local, "wb") as f:
            f.write(contents)
    elif method == "base64" and body:
        try:
            contents = base64.b64decode(body)
            if len(contents) > 1_000_000:
                raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")
            image_path_local = f"./tmp/{str(uuid.uuid4())}.png"
            os.makedirs("./tmp", exist_ok=True)
            with open(image_path_local, "wb") as f:
                f.write(contents)
        except:
            raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")
    else:
        raise HTTPException(status_code=400, detail="ERROR_BAD_INPUT_DATA")

    # حل الكابتشا الحقيقي
    solution = solve_captcha(image_path_local)

    # خصم الرصيد
    user.balance -= 0.01
    db.commit()

    return f"OK|{solution}"