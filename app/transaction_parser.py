import re


def parse_transaction(text: str) -> dict:
    raw_text = text.strip()

    amount_match = re.findall(r"\d+", raw_text.replace(".", "").replace(",", ""))
    amount = int(amount_match[-1]) if amount_match else 0

    description = raw_text

    lower_text = raw_text.lower()

    income_keywords = ["gaji", "salary", "bonus", "income", "pemasukan", "pendapatan"]
    investment_keywords = ["beli saham", "saham", "reksadana", "bibit", "stock", "investasi"]

    if any(keyword in lower_text for keyword in income_keywords):
        trx_type = "Income"
        category = "Salary"
        subcategory = "Main Income"

    elif any(keyword in lower_text for keyword in investment_keywords):
        trx_type = "Investment"
        category = "Investment"
        subcategory = "Stock / Mutual Fund"

    else:
        trx_type = "Expense"

        if any(word in lower_text for word in ["makan", "kopi", "coffee", "lunch", "dinner", "sarapan", "minuman"]):
            category = "Food & Beverage"
            subcategory = "Meal / Drink"
        elif any(word in lower_text for word in ["gojek", "grab", "bensin", "tol", "parkir"]):
            category = "Transport"
            subcategory = "Mobility"
        elif any(word in lower_text for word in ["netflix", "spotify", "bioskop", "game"]):
            category = "Entertainment"
            subcategory = "Subscription / Leisure"
        else:
            category = "Others"
            subcategory = "Uncategorized"

    return {
        "type": trx_type,
        "category": category,
        "subcategory": subcategory,
        "description": description,
        "amount": amount,
        "raw_text": raw_text,
    }