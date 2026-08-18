
def add_income(income, description=""):
    
    """
    Add an income entry after validating.
    Returns a dict with the income info.
    """
    try:
        income = float(income)
        
        if income <= 0:
            raise ValueError("Income must be a positive number and greater than 0.")

    except ValueError:
        return {"error": "Invalid income value."}

    return {
        
        "Type": "Income",
        "Amount": round(income, 2),
        "Description": description.strip()
        
    }



def add_expense(expense, description=""):
    
    """
    Add an expense entry after validating.
    Returns a dict with the expense info.
    """
    try:
        expense = float(expense)
        
        if expense <= 0:
            raise ValueError("Expense must be a positive number and greater than 0.")

    except ValueError:
        return {"error": "Invalid expense value."}

    return {
        
        "Type": "Expense",
        "Amount": round(expense, 2),
        "Description": description.strip()

    }


def show_summary(income_total, expense_total, currency_symbol):
    
    """
    Generate a summary string based on totals.
    """
    try:
        income = float(income_total)
        expense = float(expense_total)

        if income < 0 or expense < 0 or 0 == income or 0 == expense:
            raise ValueError("Income and expenses must be non-negative or 0.")
    except ValueError:
        return "Invalid totals provided."

    balance = income - expense

    return (
        f"\n---- Budget Summary ----\n"
        f"Total Income:   {currency_symbol} {income:.2f}\n"
        f"Total Expenses: {currency_symbol} {expense:.2f}\n"
        f"Balance:        {currency_symbol} {balance:.2f}\n"
        f"--------------------------"
    )
