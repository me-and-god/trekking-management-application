from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

import os
from dotenv import load_dotenv


load_dotenv()

DB_URL=os.getenv("DATABASE_URL")

if not DB_URL:
    raise RuntimeError("Database url not connected.")


engine=create_async_engine(url=DB_URL)


SessionMaker = async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)




# the database connection
async def get_db():

    async with SessionMaker() as db:
        yield db