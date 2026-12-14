import discord
from discord.ext import commands
from discord import ui

TOKEN = "MTU4MTk3OTU4MzkwODE1NTQ4Ng.GcjPFs.TGI9LAXz8qFKuVXeiLFt4F7Ea2TMbqA6QfVGr8"
AVATAR_CHANNEL_ID = 1581983836630163527

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

class OneImageView(ui.View):
    def __init__(self, img_url, owner_id):
        super().__init__(timeout=None)
        self.img_url = img_url
        self.owner_id = owner_id

    @ui.button(label="تحميل", style=discord.ButtonStyle.primary, emoji="📥")
    async def download(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_message(f"هذي صورتك 👇\n{self.img_url}", ephemeral=True)

    @ui.button(emoji="👁️", style=discord.ButtonStyle.secondary)
    async def view_btn(self, interaction: discord.Interaction, button: ui.Button):
        await interaction.response.send_message("هذي صورتك 👁️", ephemeral=True)

    @ui.button(emoji="🗑️", style=discord.ButtonStyle.secondary)
    async def delete_btn(self, interaction: discord.Interaction, button: ui.Button):
        if interaction.user.id != self.owner_id:
            await interaction.response.send_message("❌ مو صورتك", ephemeral=True)
            return
        await interaction.message.delete()
        await interaction.response.send_message("✅ انحذفت", ephemeral=True)

@bot.event
async def on_ready():
    print(f"Online ✅ {bot.user}")
    await bot.tree.sync()

@bot.tree.command(name="publish_pack", description="انشر طقم صورة صورة مع زر تحميل")
@discord.app_commands.describe(
    img1="الصورة 1 - جوال",
    img2="الصورة 2 - جوال",
    img3="الصورة 3 - بي سي",
    img4="الصورة 4 - بي سي"
)
async def publish_pack(interaction: discord.Interaction, img1: discord.Attachment, img2: discord.Attachment, img3: discord.Attachment, img4: discord.Attachment):
    await interaction.response.defer(ephemeral=True)

    images = [img1, img2, img3, img4]
    labels = ["📱 جوال 1", "📱 جوال 2", "💻 بي سي 1", "💻 بي سي 2"]
    ch = bot.get_channel(AVATAR_CHANNEL_ID)

    for img, label in zip(images, labels):
        embed = discord.Embed(color=0x2b2d31, description=f"{label}\nby: {interaction.user.mention}")
        embed.set_image(url=img.url)
        view = OneImageView(img.url, interaction.user.id)
        if ch:
            await ch.send(embed=embed, view=view)
        try:
            await interaction.user.send(embed=embed, view=view)
        except:
            pass

    await interaction.followup.send("✅ تم! نزلت 4 صور، كل صورة لحالها مع زر تحميلها", ephemeral=True)

bot.run(TOKEN)
