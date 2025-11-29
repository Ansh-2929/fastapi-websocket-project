import os
from sqlalchemy import MetaData
from databases import Database
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://pairprog_user:pairprog_pass@localhost:5432/pairprog"
)

database = Database(DATABASE_URL)
metadata = MetaData()
