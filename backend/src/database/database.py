from sqlmodel import create_engine, Session
from typing import Generator
from models.task import Task  # Import all models here
from models.user import User  # Import all models here
from dotenv import load_dotenv
import os
from sqlalchemy.pool import QueuePool
from sqlalchemy import event
import time

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://neondb_owner:npg_0HuQMmhN1krJ@ep-dark-sun-adngqycy-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

# Create engine with improved connection pooling and retry settings for Neon PostgreSQL
engine = create_engine(
    DATABASE_URL,
    echo=True,
    poolclass=QueuePool,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,    # Recycle connections every 5 minutes
    connect_args={
        "connect_timeout": 10,
    }
)

# Add event listener to handle connection recovery
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    """Set connection parameters for better reliability"""
    # This is mainly for SQLite, but keeping the pattern for consistency

@event.listens_for(engine, "checkout")
def ping_connection(dbapi_connection, connection_record, connection_proxy):
    """Test connection health before checkout"""
    # This is handled by pool_pre_ping, but adding for extra resilience
    cursor = dbapi_connection.cursor()
    try:
        cursor.execute("SELECT 1")
    except:
        # Disconnect may have been closed; raise DisconnectionError to force reconnect
        from sqlalchemy import exc
        raise exc.DisconnectionError()
    finally:
        cursor.close()


def create_db_and_tables():
    """Create database tables"""
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(bind=engine)


def get_session() -> Generator[Session, None, None]:
    """Get database session with error handling for connection issues"""
    try:
        with Session(engine) as session:
            yield session
    except Exception as e:
        # Log the error for debugging
        print(f"Database session error: {e}")
        # Re-raise the exception to be handled upstream
        raise