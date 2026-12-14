import discord
from discord.ext import commands      # 1. Komut sistemini (Bot sınıfını) içe aktarır
from bot_logic import gen_pass        # 2. Kendi yazdığımız şifre üretme fonksiyonunu çağırır

intents = discord.Intents.default()   # 3. Botun temel izinlerini ayarlar
intents.message_content = True        # 4. Botun sohbet mesajlarının içeriğini okumasına izin verir

bot = commands.Bot(command_prefix='$', intents=intents)  # 5. Ön eki '$' olan botu oluşturur

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık!')  # 6. Bot başarıyla açıldığında terminale yazar

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba {bot.user}! Ben bir Discord sohbet botuyum!')

@bot.command()
async def pasw(ctx, uzunluk: int = 10):  # 7. Kullanıcı sayı yazmazsa varsayılan 10 olur
    await ctx.send(f'Oluşturulan şifre: {gen_pass(uzunluk)}')

bot.run("")
