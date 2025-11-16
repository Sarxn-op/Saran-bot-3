# main.py
import os
import discord
from discord.ext import commands, tasks
import random
from datetime import datetime, date

# -------------------- ENVIRONMENT CONFIG --------------------
TOKEN = os.getenv("DISCORD_TOKEN")
HER_ID = int(os.getenv("HER_USER_ID", "0"))  # girlfriend's user ID
MEET_DATE = os.getenv("MEET_DATE", "")       # YYYY-MM-DD
GM_CHANNEL = os.getenv("GM_CHANNEL_ID")      # optional
GN_CHANNEL = os.getenv("GN_CHANNEL_ID")      # optional

# -------------------- BOT SETUP ------------------------------
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# -------------------- MESSAGES -------------------------------
gm_msgs = [
    "Good morning baby ❤️",
    "Good morning my love 🌅💗",
    "Rise and shine princess ☀️💕",
]

gn_msgs = [
    "Good night love 😴💗",
    "Sweet dreams baby 🌙✨",
]

love_msgs = [
    "I love you more than Python loves indentation 😘❤️",
    "You’re my whole world 💫💕",
    "You make my life beautiful 💗",
]

secret_msg = "You mean everything to him. You’re loved more than you know 🌸💗"

# -------------------- HELPERS -------------------------------
def is_her(user):
    return user.id == HER_ID

def days_until(date_str):
    try:
        y, m, d = map(int, date_str.split("-"))
        target = date(y, m, d)
        today = date.today()
        return (target - today).days
    except:
        return None

# -------------------- EVENTS -------------------------------
@bot.event
async def on_ready():
    print(f"SaranBot is online as {bot.user}")

    if not gm_task.is_running():
        gm_task.start()

    if not gn_task.is_running():
        gn_task.start()

# -------------------- COMMANDS -------------------------------
@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

@bot.command()
async def gm(ctx):
    if not is_her(ctx.author):
        return await ctx.send("Only she can use this 💗")
    await ctx.send(random.choice(gm_msgs))

@bot.command()
async def gn(ctx):
    if not is_her(ctx.author):
        return await ctx.send("Only she can use this 💗")
    await ctx.send(random.choice(gn_msgs))

@bot.command()
async def love(ctx):
    if not is_her(ctx.author):
        return await ctx.send("Only she can use this ❤️")
    await ctx.send(random.choice(love_msgs))

@bot.command()
async def secret(ctx):
    if not is_her(ctx.author):
        return await ctx.send("Not for you 🔐")
    await ctx.send(secret_msg)

@bot.command()
async def countdown(ctx, date_str=None):
    date_use = date_str or MEET_DATE

    if not date_use:
        return await ctx.send("Use `!countdown YYYY-MM-DD` or set MEET_DATE env variable.")

    d = days_until(date_use)
    if d is None:
        return await ctx.send("Invalid date format. Use YYYY-MM-DD.")
    if d < 0:
        return await ctx.send("You already met! ❤️")

    await ctx.send(f"Only **{d} days** left until {date_use} 💕✨")

# -------------------- DAILY TASKS -------------------------------
@tasks.loop(time=datetime.strptime("07:00", "%H:%M").time())
async def gm_task():
    if GM_CHANNEL:
        ch = bot.get_channel(int(GM_CHANNEL))
        if ch:
            await ch.send(random.choice(gm_msgs))
    else:
        try:
            user = await bot.fetch_user(HER_ID)
            await user.send(random.choice(gm_msgs))
        except:
            pass

@tasks.loop(time=datetime.strptime("23:00", "%H:%M").time())
async def gn_task():
    if GN_CHANNEL:
        ch = bot.get_channel(int(GN_CHANNEL))
        if ch:
            await ch.send(random.choice(gn_msgs))
    else:
        try:
            user = await bot.fetch_user(HER_ID)
            await user.send(random.choice(gn_msgs))
        except:
            pass

# -------------------- START BOT -------------------------------
if __name__ == "__main__":
    if TOKEN is None:
        print("ERROR: DISCORD_TOKEN env var not set. Exiting.")
        raise SystemExit(1)

    bot.run(TOKEN)
