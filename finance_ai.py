def analyze_finances(income, expenses):
    total_expense = sum(expenses.values())
    savings = income - total_expense

    if savings >= income * 0.3:
        risk = "Low"
    elif savings >= income * 0.1:
        risk = "Medium"
    else:
        risk = "High"

    return total_expense, savings, risk
