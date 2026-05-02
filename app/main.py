from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

from app.config import TELEGRAM_BOT_TOKEN
from app.telegram_bot import (
    start,
    handle_message,
    daily_report,
    weekly_report,
    monthly_report,
)


def main():
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("daily", daily_report))
    app.add_handler(CommandHandler("weekly", weekly_report))
    app.add_handler(CommandHandler("monthly", monthly_report))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("TheFinancialGuy bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()