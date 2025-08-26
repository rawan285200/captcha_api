from fastapi import FastAPI
from app.db.database import Base, engine
from app.api import in_php, res, solve

app = FastAPI()

# تسجيل كل الراوترات
app.include_router(in_php.router)
app.include_router(res.router)
app.include_router(solve.router)

# إنشاء الجداول لو مش موجودة
Base.metadata.create_all(bind=engine)