def get_insights(risk, expenses):
    tips = []

    highest_expense = max(expenses, key=expenses.get)

    if risk == "High":
        tips.append("Your savings are low. Consider reducing unnecessary expenses.")
        tips.append(f"High spending detected in {highest_expense}. Try optimizing it.")
    elif risk == "Medium":
        tips.append("Your budget is manageable, but can be improved.")
        tips.append(f"Monitor your spending on {highest_expense}.")
    else:
        tips.append("Great job! Your savings are healthy.")
        tips.append("Consider building an emergency fund.")

    return tips
