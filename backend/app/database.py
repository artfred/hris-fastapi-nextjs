
from dotenv import load_dotenv
import os
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base

load_dotenv()

MYSQL_USER = os.getenv("USER")
MYSQL_PASSWORD = os.getenv("PASSWORD")
MYSQL_HOST = os.getenv("HOST")
MYSQL_PORT = int(os.getenv("PORT", 5432))
MYSQL_DB = os.getenv("DB")

DATABASE_URL = f"postgresql+asyncpg://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"

# Create Async Database Engine
engine = create_async_engine(
    DATABASE_URL, 
    echo=True, 
    future=True, 
    pool_pre_ping=True  # Helps maintain long connections
)

# Create Async Session
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession
)

# Base Class for Models
Base = declarative_base()

# Dependency to get the async DB session
async def get_async_db():
    async with AsyncSessionLocal() as session:
        yield session
