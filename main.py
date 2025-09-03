
import os
from dotenv import load_dotenv
import database
from bot import run_bot  # your bot main function

load_dotenv()

if __name__ == "__main__":
    # Create database tables if they don't exist
    database.create_tables()  # make sure create_tables() is defined in database/__init__.py
    # Start the bot
    run_bot()  # this should start your Discord bot
