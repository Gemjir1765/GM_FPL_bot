import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


BOT_TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽️ GM FPL Bot\n\n"
        "Baga nagaan dhuftan!\n"
        "Botichi ijaaramuu jalqabeera. 🚀"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 GM FPL Bot\n\n"
        "/start - Bot jalqabi\n"
        "/help - Gargaarsa argadhu"
    )


def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN hin argamne!")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("GM FPL Bot started...")
    app.run_polling()


if __name__ == "__main__":
    main()
