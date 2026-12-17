# IntelliBI AI - Business KPI Engine

def calculate_revenue(units_sold: int,selling_price: float) -> float:
    """
    Calculate the total sales revenue based on units sold and selling price.

    Parameters:
    units_sold (int): The number of units sold.
    selling_price (float): The price at which each unit is sold.

    Returns:
    float: Total revenue generated.
    """
    if units_sold < 0:
        raise ValueError("Units sold cannot be negative.")  
    if selling_price < 0:
        raise ValueError("Selling price cannot be negative.")   
    
    return units_sold * selling_price


def calculate_profit_margin(profit: float, revenue: float) -> float:
    """
    Calculate the profit margin as a percentage.

    Parameters:
    profit (float): The profit earned.
    revenue (float): The total revenue generated.

    Returns:
    float: Profit margin percentage.
    """
    if revenue == 0:
        raise ValueError("Revenue cannot be zero for profit margin calculation.")   
    
    return (profit / revenue) * 100

def calculate_profit(revenue: float, expenses: float) -> float:
    """
    Calculate the profit based on revenue and expenses.

    Parameters:
    revenue (float): The total revenue generated.
    expenses (float): The total expenses incurred.

    Returns:
    float: Profit earned.
    """
    return revenue - expenses

def calculate_revenue_growth(current_revenue: float, previous_revenue: float) -> float:
    """
    Calculate the revenue growth percentage compared to the previous period.

    Parameters:
    current_revenue (float): The revenue for the current period.
    previous_revenue (float): The revenue for the previous period.

    Returns:
    float: Revenue growth percentage.
    """
    if previous_revenue == 0:
        raise ValueError("Previous revenue cannot be zero for growth calculation.")
    return ((current_revenue - previous_revenue) / previous_revenue) * 100

def determine_business_status(net_profit: float) -> str:
    """
    Determine the business status based on net profit.

    Parameters:
    net_profit (float): The net profit earned.

    Returns:
    str: Business status message.
    """
    if net_profit > 0:
        return "Profitable"
    elif net_profit < 0:
        return "Loss-making"
    else:
        return "Break-even"

    
if __name__ == "__main__":

    # Business data

    units_sold = 500
    selling_price = 45.0
    total_expenses = 15000.00
    previous_revenue = 20000.00

    try:
        # KPI calculations

        revenue = calculate_revenue(units_sold, selling_price)
        net_profit = calculate_profit(revenue, total_expenses)
        profit_margin = calculate_profit_margin(net_profit, revenue)
        revenue_growth = calculate_revenue_growth(revenue, previous_revenue)
        business_status = determine_business_status(net_profit)

    except ValueError as error:
        print(f"KPI calculation failed: {error}")

    else:
        # Display results

        print(f"Total Revenue: EUR {revenue:,.2f}")
        print(f"Net Profit: EUR {net_profit:,.2f}")
        print(f"Profit Margin: {profit_margin:.2f}%")
        print(f"Total Expenses: EUR {total_expenses:,.2f}")
        print(f"Revenue Growth: {revenue_growth:.2f}%")
        print(f"Business Status: {business_status}")