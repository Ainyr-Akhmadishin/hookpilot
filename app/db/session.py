from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from app.core.config import settings

engine = create_async_engine(url = settings.database_url, echo = False)

AsyncSession = async_sessionmaker(engine = engine, expire_on_commit=False)

