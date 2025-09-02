import os
from dotenv import load_dotenv

load_dotenv()
print(os.getenv("openai_api_key"))
print(os.getenv("discord_token"))
print(os.getenv("database_url"))
