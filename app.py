import os
import csv
import logging
import nest_asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

nest_asyncio.apply()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")

if not BOT_TOKEN or not ADMIN_CHAT_ID:
    raise RuntimeError("Не задан BOT_TOKEN или ADMIN_CHAT_ID в переменных окружения")

LEADS_CSV = os.path.join("data", "leads.csv")

def ensure_csv():
    os.makedirs(os.path.dirname(LEADS_CSV), exist_ok=True)
    if not os.path.exists(LEADS_CSV):
        with open(LEADS_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp_iso", "user_id", "username", "name", "phone", "city", "budget"])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот подбора новостроек. 🏠\nНажмите '📝 Оставить заявку' чтобы начать."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Используйте команду /start для начала.")

def build_app():
    ensure_csv()
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    return app

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app = build_app()
    app.run_polling()