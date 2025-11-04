from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import SUPABASE_DB_URL

if not SUPABASE_DB_URL:
    raise RuntimeError("DATABASE_URL no está configurada")

# Motor síncrono con psycopg3
engine = create_engine(
    SUPABASE_DB_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=5,
    future=True,
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()

# Dependencia para FastAPI (inyecta una sesión por request)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
