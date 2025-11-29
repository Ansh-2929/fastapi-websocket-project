from sqlalchemy import create_engine
from app.models.database import DATABASE_URL, metadata

# Remove +asyncpg for sync engine
sync_url = str(DATABASE_URL).replace("+asyncpg", "")
engine = create_engine(sync_url)
metadata.create_all(engine)
print("Tables created or upgraded if necessary.")
