from telegram import Update
from telegram.ext import ContextTypes

from app.transaction_parser import parse_transaction
from app.google_sheets import append_transaction
from app.report_generator import generate_report


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Halo, saya TheFinancialGuy.\n\n"
        "Kirim transaksi kamu seperti:\n"
        "- makan siang 35000\n"
        "- gaji 8900000\n"
        "- beli saham BBCA 500000\n\n"
        "Command yang tersedia:\n"
        "/daily - Report hari ini\n"
        "/weekly - Report 7 hari terakhir\n"
        "/monthly - Report bulan berjalan"
    )


async def daily_report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    report = generate_report("daily")
    await update.message.reply_text(report)


async def weekly_report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    report = generate_report("weekly")
    await update.message.reply_text(report)


async def monthly_report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    report = generate_report("monthly")
    await update.message.reply_text(report)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    try:
        transaction = parse_transaction(text)
        append_transaction(transaction)

        reply = (
            "✅ Transaksi berhasil dicatat.\n\n"
            f"Type: {transaction['type']}\n"
            f"Category: {transaction['category']}\n"
            f"Subcategory: {transaction['subcategory']}\n"
            f"Amount: Rp{transaction['amount']:,}".replace(",", ".") + "\n"
            f"Description: {transaction['description']}"
        )

        await update.message.reply_text(reply)

    except Exception as e:
        await update.message.reply_text(
            "❌ Gagal mencatat transaksi.\n"
            f"Error: {str(e)}"
        )