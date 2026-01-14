from mcp_server.tools.drone_selector import recommend_drone

result = recommend_drone(
    budget=400000,
    use_case="Agriculture",
    payload_required=1.0
)

print(result)
