import os
import logging

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

logger = logging.getLogger(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")

Base = declarative_base()

engine = None
SessionLocal = None

if DATABASE_URL:
    engine = create_engine(DATABASE_URL)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    if engine is None:
        logger.info("DATABASE_URL not set — skipping database initialization")
        return
    try:
        # Import models so their tables are registered on Base.metadata
        from app import models  # noqa: F401
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created (or already exist)")
    except Exception as exc:
        logger.warning("Could not initialize database: %s", exc)
