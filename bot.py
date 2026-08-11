from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ====== НАСТРОЙКИ ======
BOT_TOKEN = "8910769263:AAF6i9jmRohI2BM7IX1E3CsyyXmweERLV5E"
MY_ID = 8341906826
# =====================

main_keyboard = [["Написать viw gh по поводу дела"]]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    markup = ReplyKeyboardMarkup(main_keyboard, resize_keyboard=True)
    await update.message.reply_text("Нажмите кнопку, чтобы отправить сообщение:", reply_markup=markup)

async def letter_to_me(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["waiting"] = True
    await update.message.reply_text("Опишите ваше дело, я перешлю его viw gh:")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("waiting"):
        user = update.effective_user
        await context.bot.send_message(
            chat_id=MY_ID,
            text=f"Новое дело от @{user.username or user.full_name} (ID {user.id}):\n\n{update.message.text}"
        )
        await update.message.reply_text("Передал. Ожидайте ответа.")
        context.user_data["waiting"] = False
        markup = ReplyKeyboardMarkup(main_keyboard, resize_keyboard=True)
        await update.message.reply_text("Можете отправить ещё одно дело:", reply_markup=markup)

if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex(r"^Написать viw gh по поводу дела$"), letter_to_me))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    print("Бот запущен...")
    app.run_polling()