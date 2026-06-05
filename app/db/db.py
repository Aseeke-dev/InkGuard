from sqlalchemy import create_engine
from app.core.config import Settings
from sqlalchemy.orm import sessionmaker

settings = Settings()
engine = create_engine(settings.DATABASE_URL, echo=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()