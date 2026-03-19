import discord
from discord.ext import commands

# INTENTS
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True
intents.voice_states = True

# BOT
bot = commands.Bot(
    command_prefix="=",
    intents=intents,
    help_command=None
)

@bot.event
async def on_ready():
    print(f"Bot connecté : {bot.user}")

# =vc (SANS EMBED)
@bot.command()
async def vc(ctx):
    total = sum(len(vc.members) for vc in ctx.guild.voice_channels)
    await ctx.send(f"Il y a `{total}` membres en vocal sur {ctx.guild.name}")

# =find (SANS EMBED + PING SALON)
@bot.command()
async def find(ctx, member: discord.Member = None):

    if member is None:
        await ctx.send("Vous devez spécifier un membre.")
        return

    if member.voice and member.voice.channel:
        await ctx.send(
            f"{member.mention} est actuellement dans la vocal {member.voice.channel.mention}"
        )
    else:
        await ctx.send(
            f"{member.mention} n'est pas en vocal"
        )

# =stats (EMBED GRIS)
@bot.command()
async def stats(ctx):
    guild = ctx.guild

    membres = guild.member_count

    en_ligne = sum(
        1 for m in guild.members
        if m.status in (
            discord.Status.online,
            discord.Status.idle,
            discord.Status.dnd
        )
    )

    en_vocal = 0
    mute = 0
    stream = 0

    for vc in guild.voice_channels:
        for member in vc.members:
            en_vocal += 1

            if member.voice.self_mute:
                mute += 1

            if member.voice.self_stream:
                stream += 1

    boosts = guild.premium_subscription_count

    embed = discord.Embed(
        title="Statistiques Jeinero 🍹",
        description=(
            f"*Membres :* **{membres}**\n"
            f"*En ligne :* **{en_ligne}**\n"
            f"*En vocal :* **{en_vocal}**\n"
            f"*Mute :* **{mute}**\n"
            f"*En stream :* **{stream}**\n"
            f"*Boosts :* **{boosts}**"
        ),
        color=discord.Color.from_rgb(54, 57, 63)
    )

    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)

    await ctx.send(embed=embed)

# =help (EMBED MINIMAL)
@bot.command()
async def help(ctx):
    embed = discord.Embed(
        title="Commandes",
        description=(
            "`=vc` <:Shizoku_fleche:1483969302339260557> Nombre de membres en vocal\n"
            "`=stats` <:Shizoku_fleche:1483969302339260557> Statistiques du serveur\n"
            "`=find @membre` <:Shizoku_fleche:1483969302339260557> Voir si un membre est en vocal"
        ),
        color=discord.Color.from_rgb(54, 57, 63)
    )

    await ctx.send(embed=embed)

# LANCEMENT
import os
bot.run(os.getenv("TOKEN"))