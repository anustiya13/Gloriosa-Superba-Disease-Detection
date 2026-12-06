import os
os.environ["DISABLE_SQLALCHEMY_CEXT"] = "1"

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# Create engine with fallback mechanism
def get_engine():
    try:
        connect_args = {}
        if settings.DATABASE_URL.startswith("sqlite"):
            connect_args["check_same_thread"] = False
        
        eng = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True if not settings.DATABASE_URL.startswith("sqlite") else False,
            connect_args=connect_args,
            echo=settings.DEBUG,
        )
        # Test connection
        with eng.connect() as conn:
            pass
        return eng
    except Exception as e:
        sqlite_path = "/tmp/gloriosa_ai.db" if os.environ.get("VERCEL") else "./gloriosa_ai.db"
        print(f"[WARNING] Database connection to '{settings.DATABASE_URL}' failed: {e}")
        print(f"[INFO] Falling back to SQLite database at '{sqlite_path}'...")
        return create_engine(
            f"sqlite:///{sqlite_path}",
            connect_args={"check_same_thread": False},
            echo=settings.DEBUG,
        )

engine = get_engine()

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all ORM models
Base = declarative_base()

_tables_initialized = False


def create_tables():
    """
    Create all tables defined in models.
    Called on application startup and lazily before first DB session.
    """
    global _tables_initialized
    if _tables_initialized:
        return
    import app.models  # noqa: F401 — ensure all ORM models are registered on Base
    Base.metadata.create_all(bind=engine)
    _tables_initialized = True


def get_db():
    """
    FastAPI dependency that yields a database session.
    Guarantees session is closed after each request.
    """
    create_tables()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
