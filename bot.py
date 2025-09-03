import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from database.models import SessionTable, Message
from database.engine import engine
from sqlmodel import Session
import openai
import asyncio

load_dotenv()

DISCORD_TOKEN = os.getenv("discord_token")
OPENAI_KEY = os.getenv("openai_api_key")
openai.api_key = OPENAI_KEY

intents = discord.Intents.default()
intents.messages = True
intents.guilds = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Function to get AI response using new OpenAI API
async def get_ai_response(user_message):
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",  # ya gpt-4
            messages=[{"role": "user", "content": user_message}],
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print("OpenAI Error:", e)
        return "Sorry, I couldn't process your request."

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # Save message to DB
    with Session(engine) as session:
        db_session = SessionTable(channel_id=str(message.channel.id), is_dm=not message.guild)
        session.add(db_session)
        session.commit()
        msg = Message(author=str(message.author), text=message.content, session_id=db_session.id)
        session.add(msg)
        session.commit()

    # Check if bot is mentioned or message starts with command prefix
    if bot.user in message.mentions or message.content.startswith("!"):
        # Remove bot mention from message
        user_msg = message.content.replace(f"<@{bot.user.id}>", "").strip()
        # Get AI response
        reply = await get_ai_response(user_msg)
        await message.channel.send(reply)

    await bot.process_commands(message)

def run_bot():
    bot.run(DISCORD_TOKEN)

if __name__ == "__main__":
    run_bot()
