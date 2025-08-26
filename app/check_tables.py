from app.db.database import Base, engine
from app.models import models   # 👈 استدعاء الموديلز مهم

print("الجداول اللي SQLAlchemy شايفها:")
for table_name in Base.metadata.tables.keys():
    print("-", table_name)
