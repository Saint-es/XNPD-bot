import discord
from discord import app_commands
from discord.ext import commands
import asyncio

# =======================
# CONFIG
# =======================
TOKEN = "MTQ1OTg5NDMyNzIxMDY3MjEzOA.Gj0jA1.YEbQNVkplG-_qE5llIDq9bKWIfKtsCjNAbyzpo"  # <-- PUT YOUR BOT TOKEN HERE
ROLE_ID = 1253410209657786450  # Role to give and remove

# =======================
# BOT SETUP
# =======================
intents = discord.Intents.default()
intents.members = True  # REQUIRED to manage roles

bot = commands.Bot(command_prefix="!", intents=intents)

# =======================
# EVENTS
# =======================
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    await bot.tree.sync()
    print("Slash commands synced.")

# =======================
# SLASH COMMAND
# =======================
@bot.tree.command(
    name="goloa",
    description="Get the Goloa role for a specified number of days"
)
@app_commands.describe(days="Number of days you want the role")
async def goloa(interaction: discord.Interaction, days: int):

    if days <= 0:
        await interaction.response.send_message(
            "❌ Days must be greater than 0.",
            ephemeral=True
        )
        return

    role = interaction.guild.get_role(ROLE_ID)
    member = interaction.user

    if role is None:
        await interaction.response.send_message(
            "❌ Role not found.",
            ephemeral=True
        )
        return

    if role in member.roles:
        await interaction.response.send_message(
            "⚠️ You already have this role.",
            ephemeral=True
        )
        return

    # Add role
    await member.add_roles(role)

    await interaction.response.send_message(
        f"✅ You have been given **{role.name}** for **{days} day(s)**.",
        ephemeral=True
    )

    # Remove role after time expires
    async def remove_role_later():
        await asyncio.sleep(days * 86400)  # days → seconds
        if role in member.roles:
            await member.remove_roles(role)

    bot.loop.create_task(remove_role_later())

# =======================
# RUN BOT
# =======================
bot.run(TOKEN)
