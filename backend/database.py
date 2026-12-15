from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Database file location
# expenses.db: The file where our expense data will be stored.
DATABASE_URL = "sqlite:///./expenses.db"

# Create database engine
# create_engine: Connects Python to our SQLite database.
engine = create_engine(
    # DATABASE_URL: Tells Python where the database file is located.
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create database session
# SessionLocal: Helps us perform database operations like adding, reading and deleting expenses.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for database tables
# Base: The starting point for creating database tables.
Base = declarative_base()


def get_db():
    # SessionLocal() opens a database session
    db = SessionLocal()
    try:
        # yield db gives that session to our API.
        yield db
    finally:
        # db.close() closes the session after the API finishes.
        db.close()
