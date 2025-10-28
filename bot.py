import os
import discord
from discord.ext import commands

# On active l'accès au contenu des messages
intents = discord.Intents.default()
intents.message_content = True  

# On définit le préfixe des commandes, ici "!"
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Connecté en tant que {bot.user} (id: {bot.user.id})")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong !")

if __name__ == "__main__":
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("La variable d'environnement DISCORD_TOKEN n'est pas définie.")
    bot.run(token)
