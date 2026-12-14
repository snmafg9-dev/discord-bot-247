import discord
from discord.ext import commands
from discord import ui
import os
from flask import Flask
from threading import Thread

TOKEN = os.getenv("MTU4MTk3OTU4MzkwODE1NTQ4Ng.GcjPFs.TGI9LAXz8qFKuVXeiLFt4F7Ea2TMbqA6QfVGr8")
AVATAR_CHANNEL_ID = 1581983836630163527

# Keep Alive for Render
app = Flask('')

@app.route('/')
def home():
    return "Bot is Online!"

def run():
    app.run(host='0.0.0.0', port=10000)

Thread(target=run).start()

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class OneImageView(ui.View):
    def __init__(self, img_url, owner_id):
        super().__init__(timeout=None)
        self.img_url = img_url
        self.owner_id = owner_id

    @ui.button(label="Download", style=discord.ButtonStyle.primary, emoji="📥")
    async def download(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_message(f"Here is your image:\n{self.img_url}", ephemeral=True)

    @ui.button(emoji="👁️", style=discord.ButtonStyle.secondary)
    async def view_btn(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_message("Here is your image", ephemeral=True)

    @ui.button(emoji="🗑️", style=discord.ButtonStyle.secondary)
    async def delete_btn(self, interaction: discord.Interaction, button: ui.Button):
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message("Not yours", ephemeral=True)
            return
        await interaction.message.delete()
        await interaction.response.send_message("Deleted", ephemeral=True)

@bot.event
async def on_ready():
    print(f"Online {bot.user}")
    await bot.tree.sync()

@bot.tree.command(name="publish_pack", description="Publish a pack image by image with download button")
@discord.app_commands.describe(
    img1="Image 1",
    img2="Image 2",
    img3="Image 3",
    img4="Image 4"
)
async def publish_pack(interaction: discord.Interaction, img1: discord.Attachment, img2: discord.Attachment, img3: discord.Attachment, img4: discord.Attachment):
    await interaction.response.defer(ephemeral=True)
    images = [img1, img2, img3, img4]
    ch = bot.get_channel(AVATAR_CHANNEL_ID)
    for img in images:
        embed = discord.Embed(color=0x2b2d31, description=f"by: {interaction.user.mention}")
        embed.set_image(url=img.url)
        view = OneImageView(img.url, interaction.user.id)
        if ch:
            await ch.send(embed=embed, view=view)
        try:
            await interaction.user.send(embed=embed, view=view)
        except:
            pass
    await interaction.followup.send("Done! Published 4 images, each one with its own download button", ephemeral=True)

bot.run(TOKEN)
