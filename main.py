import discord
import random

from discord.ext import commands
from password_gen import generate_password

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Jesteś zalogowany jako {bot.user.name}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Witaj, {ctx.author.mention}!')

@bot.command()
async def zaba(ctx, length: int = 5):
    await ctx.send(':frog:' * length)

@bot.command()
async def haslo(ctx, length: int = 12):
    password = generate_password(length)
    await ctx.send(f'Twoje wygenerowane haslo: `{password}`')

@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)


@bot.command(description="For when you wanna settle the score some other way")
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))

    global punkty_komputera,punkty_gracza , punkty_gracza

@bot.command()
async def gra(ctx, wybor: str):
    punkty_komputera = 0
    punkty_gracza = 0

    opcje = ['kamień', 'papier', 'nożyczki']

    if wybor not in opcje:
        await ctx.send(f'Nieprawidłowy wybór! Wybierz spośród: {", ".join(opcje)}')
        return

    komputer = random.choice(opcje)

    await ctx.send(f'Komputer wybrał: {komputer}')
    await ctx.send(f'Ty wybrałeś: {wybor}')

    if wybor == komputer:
        await ctx.send('Remis!')
    elif (wybor == 'kamień' and komputer == 'nożyczki') or \
         (wybor == 'papier' and komputer == 'kamień') or \
         (wybor == 'nożyczki' and komputer == 'papier'):
        await ctx.send('Wygrałeś!')
        punkty_gracza += 1
    else:
        await ctx.send('Przegrałeś!')
        punkty_komputera += 1

    await ctx.send(
        f'Punkty gracza: {punkty_gracza}, Punkty komputera: {punkty_komputera}')

@bot.command()
async def moneta(ctx):
    strona = random.randint(1,2)
    if strona == 1:
        await ctx.send(f'orzeł!')
    if strona == 2:
        await ctx.send(f'reszka!')

    


bot.run('Tajny token')
