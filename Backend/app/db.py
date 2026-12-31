import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker

from .models import Base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "Thiếu DATABASE_URL trong file .env, ví dụ: "
        "DATABASE_URL=postgresql+psycopg2://postgres:matkhau@localhost:5432/tapo"
    )

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

# Session theo từng request/thread; được đóng ở teardown trong create_app()
db_session = scoped_session(SessionLocal)


def init_db() -> None:
    """Tạo các bảng còn thiếu từ model (không sửa bảng đã có)."""
    Base.metadata.create_all(bind=engine)
