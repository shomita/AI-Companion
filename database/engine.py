# engine.py
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("database_url")

# Engine create karo with SSL mode
engine = create_engine(
    DATABASE_URL,
    connect_args={"sslmode": "require"},  # Remote DB ke liye
    echo=True  # debugging ke liye
)
