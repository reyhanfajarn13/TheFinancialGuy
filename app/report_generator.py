from datetime import datetime, timedelta
import pandas as pd

from app.google_sheets import read_raw_data


def format_rupiah(amount: float) -> str:
    return f"Rp{int(amount):,}".replace(",", ".")


def generate_report(period: str) -> str:
    df = read_raw_data()

    if df.empty:
        return "Belum ada data transaksi yang tercatat."

    today = pd.Timestamp(datetime.now().date())

    if period == "daily":
        start_date = today
        end_date = today
        title = f"Daily Financial Report - {today.strftime('%d %B %Y')}"

    elif period == "weekly":
        start_date = today - pd.Timedelta(days=6)
        end_date = today
        title = (
            f"Weekly Financial Report\n"
            f"{start_date.strftime('%d %B %Y')} - {end_date.strftime('%d %B %Y')}"
        )

    elif period == "monthly":
        start_date = today.replace(day=1)
        end_date = today
        title = f"Monthly Financial Report - {today.strftime('%B %Y')}"

    else:
        return "Period tidak valid."

    filtered = df[
        (df["Date"] >= start_date) &
        (df["Date"] <= end_date)
    ]

    if filtered.empty:
        return f"{title}\n\nBelum ada transaksi pada periode ini."

    income = filtered.loc[filtered["Type"] == "Income", "Amount"].sum()
    expense = filtered.loc[filtered["Type"] == "Expense", "Amount"].sum()
    investment = filtered.loc[filtered["Type"] == "Investment", "Amount"].sum()

    cashflow = income - expense - investment

    expense_df = filtered[filtered["Type"] == "Expense"]

    if not expense_df.empty:
        top_categories = (
            expense_df
            .groupby("Category")["Amount"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )
    else:
        top_categories = pd.Series(dtype=float)

    report = f"📊 {title}\n\n"
    report += "Summary:\n"
    report += f"Income: {format_rupiah(income)}\n"
    report += f"Expense: {format_rupiah(expense)}\n"
    report += f"Investment: {format_rupiah(investment)}\n"
    report += f"Cashflow: {format_rupiah(cashflow)}\n\n"

    report += "Top Spending Category:\n"

    if top_categories.empty:
        report += "- Tidak ada pengeluaran\n"
    else:
        for category, amount in top_categories.items():
            report += f"- {category}: {format_rupiah(amount)}\n"

    report += "\nInsight:\n"

    if income > 0:
        expense_ratio = expense / income
        investment_ratio = investment / income

        report += f"- Expense ratio: {expense_ratio:.1%}\n"
        report += f"- Investment ratio: {investment_ratio:.1%}\n"

        if expense_ratio > 0.6:
            report += "- Pengeluaran cukup tinggi dibanding income. Perlu mulai dikontrol.\n"
        else:
            report += "- Pengeluaran masih relatif terkendali.\n"

        if investment_ratio >= 0.3:
            report += "- Investment rate sangat baik. Keep it up.\n"
        elif investment_ratio >= 0.15:
            report += "- Investment rate cukup baik, masih bisa ditingkatkan.\n"
        else:
            report += "- Investment rate masih rendah. Coba tingkatkan porsi investasi secara bertahap.\n"

    else:
        report += "- Belum ada income tercatat pada periode ini, jadi ratio belum bisa dihitung.\n"

    return report