import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".a ", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}")

@bot.command()
async def test(ctx):
    await ctx.send("Bot is working 24/7 🚀")

bot.run(os.getenv("TOKEN"))