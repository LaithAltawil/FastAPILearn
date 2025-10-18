from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import sys
from Logging.MainLog import MLLogger

# Initialize logger
logger = MLLogger(name="TaskDB", log_dir="logs")

# Database URL
DATABASE_URL = "sqlite:///./tasks.db"
logger.info(f"Database URL configured: {DATABASE_URL}")

# Create engine
try:
    logger.debug("Creating database engine")
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
    logger.info("Database engine created successfully")
except Exception as e:
    logger.exception("Failed to create database engine")
    raise

# Session factory
try:
    logger.debug("Creating session factory")
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    logger.info("Session factory created successfully")
except Exception as e:
    logger.exception("Failed to create session factory")
    raise

# Base class
Base = declarative_base()
logger.debug("Declarative base class initialized")


# Task model
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(500))
    completed = Column(Boolean, default=False)


logger.info("Task model defined with table name: tasks")


# Create database function
def create_database():
    try:
        logger.info("Starting database creation process")
        logger.debug(f"Creating tables for Base metadata with {len(Base.metadata.tables)} table(s)")

        Base.metadata.create_all(bind=engine)

        logger.info("Database and tables created successfully!")
        logger.debug(f"Tables created: {list(Base.metadata.tables.keys())}")
        print("Database and tables created successfully!")

    except Exception as e:
        logger.exception("Failed to create database and tables")
        logger.error(f"Error details: {str(e)}")
        raise


if __name__ == "__main__":
    try:
        logger.info("Application started")
        create_database()
        logger.info("Application completed successfully")
    except Exception as e:
        logger.critical("Application terminated due to error")
        sys.exit(1)

