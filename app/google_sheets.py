from datetime import datetime
import gspread
from google.oauth2.service_account import Credentials
import pandas as pd

from app.config import GOOGLE_SHEET_NAME, GOOGLE_CREDENTIALS_PATH


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def get_worksheet():
    credentials = Credentials.from_service_account_file(
        GOOGLE_CREDENTIALS_PATH,
        scopes=SCOPES,
    )

    client = gspread.authorize(credentials)
    spreadsheet = client.open(GOOGLE_SHEET_NAME)
    worksheet = spreadsheet.worksheet("RAW_DATA")

    return worksheet


def append_transaction(transaction: dict):
    worksheet = get_worksheet()

    now = datetime.now()

    row = [
        now.strftime("%Y-%m-%d %H:%M:%S"),
        now.strftime("%Y-%m-%d"),
        now.strftime("%H:%M:%S"),
        transaction["type"],
        transaction["category"],
        transaction["subcategory"],
        transaction["description"],
        transaction["amount"],
        "Telegram",
        transaction["raw_text"],
    ]

    worksheet.append_row(row)

def read_raw_data() -> pd.DataFrame:
    worksheet = get_worksheet()
    records = worksheet.get_all_records()

    if not records:
        return pd.DataFrame()

    df = pd.DataFrame(records)

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    if "Amount" in df.columns:
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)

    return df