from sqlalchemy import Column, Integer, String, Float, Text
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    api_key = Column(String, unique=True, index=True)
    balance = Column(Float, default=10.0)  # رصيد مبدئي

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(String, unique=True, index=True)
    image_path = Column(String, nullable=True)
    image_base64 = Column(Text, nullable=True)
    status = Column(String, default="PENDING")  # PENDING, DONE, ERROR
    solution = Column(String, nullable=True)
    user_id = Column(Integer)  # ربط بالمستخدم