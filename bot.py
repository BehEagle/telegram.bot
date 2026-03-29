import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler

# Hazillar ro'yxati
jokes = [
    "Ikki do‘st uchrashibdi: biri ikkinchisiga dedi: — Sen qanaqa mashina haydayapsan? — Qancha tez, shuncha qimmat 😄",
    "Topishmoq: Qaysi oyda 28 kun bor? — Barcha oylar! 😆",
    "O‘qituvchi: — Agar yer qattiq bo‘lsa nima bo‘ladi? Talaba: — O‘simliklar yiqiladi 😂",
    "Bir bola ota-onasiga dedi: — Bugun maktabda hech narsa o‘rgandim, lekin juda kulgili edi 😆"
]

# /start buyrug‘i
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("Hazil eshitish 😂", callback_data="hazil")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Salom! Men sening kulgili botingman 🤖\n"
        "Tugmani bosib hazil eshiting:",
        reply_markup=reply_markup
    )

# Tugmalarni ishlash funksiyasi
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "hazil":
        # Tasodifiy hazil tanlash
        text = random.choice(jokes)
        # Inline tugma saqlanadi: yana hazil tugmasi
        keyboard = [[InlineKeyboardButton("Yana hazil 😂", callback_data="hazil")],
                    [InlineKeyboardButton("Hazillarni tugatdim ✅", callback_data="finish")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(text=text, reply_markup=reply_markup)

    elif data == "finish":
        # Foydalanuvchi hazillarni tugatdi, kimligini tanlash
        keyboard = [
            [InlineKeyboardButton("Marjona", callback_data="Marjona")],
            [InlineKeyboardButton("Munisa", callback_data="Munisa")],
            [InlineKeyboardButton("Bahoraxonim", callback_data="Bahoraxonim")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            text="Hazillar tugadi! Endi sen kimligingni tanla:",
            reply_markup=reply_markup
        )

    elif data == "Marjona":
        await query.edit_message_text(
            text="Marjona, kosmonaft bulsang Marsdan menga estalik olib kelgin xo'p 😉"
        )

    elif data == "Munisa":
        await query.edit_message_text(
            text="O‘tib ketgan tug'ilgan kuning bilan tabriklayman, iloyim katta qiz bo‘l 😄"
        )

    elif data == "Bahoraxonim":
        await query.edit_message_text(
            text="Bahoraxonim, yaxshimisiz? 😊"
        )

# Bot ishga tushirish
if __name__ == '__main__':
    app = ApplicationBuilder().token("8728947116:AAFDmkKrQkpSdB-pp3vUT6SetWAK2e7iI5k").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    print("Bot ishga tushdi...")
    app.run_polling()