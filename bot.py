import discord
from modelo import get_class
from discord.ext import commands
 
intents = discord.Intents.default()
intents.message_content = True
 
bot = commands.Bot(command_prefix='$', intents=intents)
 
@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
 
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')
 
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
 
@bot.command()
async def saludo(ctx):
    await ctx.send(f"Hola {ctx.author.mention} bienvenido!")
@bot.command()
async def recibir(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{file_name}")
            await ctx.send(get_class(model="keras_model.h5", label="labels.txt", image=f"./{attachment.filename}") )
 
    else:
        await ctx.send(f"No me enviaste la imagen!")
 
bot.run("")
