# database.py
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine
from config import get_settings

# ✅ settings 객체 먼저 가져오기
settings = get_settings()

# ✅ DB URL 문자열을 올바르게 구성
SQLALCHEMY_DATABASE_URL = (
    f"mysql+mysqldb://{settings.database_username}:{settings.database_password}@127.0.0.1/crud_practice"
)

# ✅ SQLAlchemy 엔진과 세션 생성
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ✅ Base 클래스 정의 (ORM 모델들이 상속받게 됨)
class Base(DeclarativeBase):
    pass
