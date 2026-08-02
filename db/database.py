from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from config.config import settings
from sqlalchemy import text

engine = create_async_engine(
    url = settings.DATABASE_URL,
    echo = True,
    pool_size = 5,
    max_overflow = 10,
)

async_session = async_sessionmaker(
    engine,
    expire_on_commit=False
)