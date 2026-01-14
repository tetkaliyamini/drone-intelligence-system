def calculate_roi(
    initial_investment: int,
    monthly_cost: int,
    monthly_revenue: int
):
    net_profit = monthly_revenue - monthly_cost

    if net_profit <= 0:
        return {
            "roi_percentage": 0,
            "break_even_months": None,
            "status": "Not profitable"
        }

    break_even = initial_investment / net_profit
    roi_percentage = (net_profit * 12 / initial_investment) * 100

    return {
        "monthly_profit": net_profit,
        "break_even_months": round(break_even, 2),
        "annual_roi_percentage": round(roi_percentage, 2)
    }
