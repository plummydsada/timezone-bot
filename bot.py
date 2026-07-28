import discord
from discord.ext import tasks
import asyncio
from datetime import datetime, timedelta
import pytz

TOKEN = "MTUzMTM2NjcwNzUzOTQ3NjYzMQ.Gbyc0n.m9l7DbNa7bK5AkeilYn4sg-i8jJpZzopzC7ML0"
CHANNEL_ID = 1530632434897518623  # ← Replace with your real #timezones channel ID

CITIES = [
    ("🇧🇷", "São Paulo", "America/Sao_Paulo"),
    ("🇵🇱", "Warsaw", "Europe/Warsaw"),
    ("🇸🇦", "Dammam", "Asia/Riyadh"),
    ("🇸🇬", "Singapore", "Asia/Singapore"),
    ("🇯🇵", "Tokyo", "Asia/Tokyo"),
    ("🇦🇺", "Sydney", "Australia/Sydney"),
]

def format_times():
    now = datetime.now(pytz.utc)
    lines = []
    for flag, name, tz_name in CITIES:
        local = now.astimezone(pytz.timezone(tz_name))
        star = " ⭐" if 8 <= local.hour <= 22 else ""
        lines.append(f"{flag} {name}: **{local.strftime('%H:%M')}**{star}")
    return "\n".join(lines)

class Bot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())

    async def on_ready(self):
        print(f"Logged in as {self.user}")
        self.post.start()

    @tasks.loop(minutes=60)
    async def post(self):
        channel = self.get_channel(CHANNEL_ID)
        if channel:
            embed = discord.Embed(
                title="Server Region Times",
                description=format_times(),
                color=0x2f3136
            )
            await channel.send(embed=embed)

    @post.before_loop
    async def before_post(self):
        await self.wait_until_ready()
        # Align to next :00
        now = datetime.now()
        next_hour = (now + timedelta(hours=1)).replace(minute=0, second=10)
        await asyncio.sleep((next_hour - now).total_seconds())

bot = Bot()
bot.run(MTUzMTM2NjcwNzUzOTQ3NjYzMQ.Gbyc0n.m9l7DbNa7bK5AkeilYn4sg-i8jJpZzopzC7ML0)