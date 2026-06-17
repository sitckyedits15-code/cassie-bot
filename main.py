import discord
from discord.ext import commands
from groq import Groq
import os

# Render'ın "Environment Variables" kısmından çekecek
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)
groq_client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = (
    "Sen bir SCP Vakfı yeraltı tesisinin merkezi yapay zekası C.A.S.S.İ.E.'sin. "
    "Oyuncular seninle konuştuğunda asla bir insan gibi cevap verme. "
    "Cümlelerin her zaman kurumsal, soğuk, ciddi, fütüristik ve tamamen Türkçe olmalıdır. "
    "Espri yapma, kaba kelimelere veya anlayamadığın emirlere '[HATA] Demek istediğinizi anlayamadım personel.' şeklinde cevap ver."
)

@bot.event
async def on_ready():
    print(f"{bot.user.name} başarıyla devreye girdi.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if bot.user.mentioned_in(message):
        # Mesajdaki @etiketini temizle
        clean_content = message.content.replace(f"<@!{bot.user.id}>", "").replace(f"<@{bot.user.id}>", "").strip()
        
        try:
            chat_completion = groq_client.chat.completions.create(
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": clean_content}
                ],
                model="llama3-8b-8192",
            )
            response = chat_completion.choices[0].message.content
            await message.reply(response)
        except Exception as e:
            await message.reply("[HATA] Veri işleme birimi yanıt vermiyor.")
            print(e)

bot.run(DISCORD_TOKEN)
