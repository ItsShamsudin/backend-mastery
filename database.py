from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# 1. The Connection String
# We are using "SQLite". It is a database that lives in a single file.
# It will create a file named 'courses.db' on your computer.
DATABASE_URL = "sqlite:///./courses.db"

# 2. The Engine (The Motor)
# This is what actually talks to the database file.
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# 3. The Session (The Workspace)
# Every time we want to read/write data, we open a "Session".
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. The Base Class
# All our database models will inherit from this class.
class Base(DeclarativeBase):
    pass
# Add this to the bottom of database.py
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()