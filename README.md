# AI Companion

AI Companion is a Discord bot powered by OpenAI that can interact with users, store conversations in a database, and provide intelligent responses.

## Features

- Responds to user messages on Discord.
- Stores conversation history in a PostgreSQL database.
- Supports direct messages and server channels.
- Powered by OpenAI API for generating intelligent responses.
- Easy setup with `.env` configuration.

## Tech Stack

- **Python 3.10+**
- **Discord.py** for Discord bot integration
- **SQLModel & SQLAlchemy** for database management
- **PostgreSQL** for storing messages and sessions
- **OpenAI API** for AI-based responses
- **dotenv** for environment variable management

## Folder Structure

aicompanion/
│
├── bot.py # Bot main logic
├── main.py # Entry point
├── notes.md
├── .gitignore
├── .env # Environment variables (not pushed to GitHub)
├── database/ # Database models and engine
│ ├── init.py
│ ├── engine.py
│ └── models.py

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/username/aicompanion.git
cd aicompanion
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Create a .env file in the root directory with the following variables:

ini
Copy code
DISCORD_TOKEN=your_discord_bot_token
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=your_postgresql_database_url
Run the bot:

bash
Copy code
python main.py
