import discord
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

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
async def detect(ctx):
    name= "Miraç Efe"
    await ctx.send(f'Algılama başladı! {bot.user}!')
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            filename = attachment.filename
            filepath = f"images/{filename}"
            await attachment.save(filepath)
    else:
        await ctx.send("Lütfen fotoğraf yükleyin!")

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./images/{file_name}")
            await ctx.send(f"Saved the images to ./images/{file_name}")
            await ctx.send(get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=f"./images/{file_name}"))

            if result[0] == "Xbox Özel Oyunu\n":
                await ctx.send("The image is classified as: pigeon")
            elif result[0] == "Playstation Özel Oyunu\n":
                await ctx.send("The image is classified as: sparrow")

    else:
        await ctx.send("You forgot to upload the image:(")

bot.run("MTQ1MjcwMzEzNzEyMTk2NDIyNg.G0nuHW.5pDDmoD9ShKLke_6rQ-aladF25S8DUUFWlE40I")
