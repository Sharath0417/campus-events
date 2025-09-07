from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 🔑 Connection URL with your password
# Correct way: URL-encode @ as %40
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:Patil%402004@localhost:5432/campusdb"


# Create engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
