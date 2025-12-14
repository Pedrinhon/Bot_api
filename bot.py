import discord
from bot_api import dog_image

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command('dog')
async def dog(ctx):
    image_url = dog_image()
    await ctx.send(image_url)

#O token 
bot.run("SEU TOKEN!!!!!!!!!")
