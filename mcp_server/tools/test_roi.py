from mcp_server.tools.roi import calculate_roi

result = calculate_roi(
    initial_investment=500000,
    monthly_cost=50000,
    monthly_revenue=120000
)

print(result)
