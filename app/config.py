import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GOOGLE_SHEET_NAME = os.getenv("GOOGLE_SHEET_NAME")
GOOGLE_CREDENTIALS_PATH = os.getenv("GOOGLE_CREDENTIALS_PATH")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN belum diisi di .env")

if not GOOGLE_SHEET_NAME:
    raise ValueError("GOOGLE_SHEET_NAME belum diisi di .env")

if not GOOGLE_CREDENTIALS_PATH:
    raise ValueError("GOOGLE_CREDENTIALS_PATH belum diisi di .env")