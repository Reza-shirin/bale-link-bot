import os
from balethon import Client
from balethon.types import InlineKeyboardMarkup, InlineKeyboardButton

# توکن به صورت امن از متغیر محیطی خونده میشه. بعدا تو Render تنظیمش می‌کنیم.
BOT_TOKEN = os.environ[1922363161:dtdeDceXXInhFEtF_9iWvu1SwXFhlVi9gOcURL]

bot = Client(BOT_TOKEN)

# این بخش: هر وقت کسی /start رو بفرسته، ربات یک دکمه زیبا براش میفرسته
@bot.on_message()
async def send_link_button(message):
    if message.text == "/start":
        # دکمه‌ای که کاربر روش کلیک می‌کنه و لینک باز میشه
        my_button = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔗 کلیک کن و لینک رو بگیر", url=https://ble.ir/yeganehfallahpoor)]
        ])
        await message.reply(
            "سلام! 😊 برای دریافت لینک، روی دکمه زیر کلیک کن.",
            reply_markup=my_button
        )

if __name__ == "__main__":
    print("ربات روشن شد و داره کار می‌کنه...")
    bot.run()