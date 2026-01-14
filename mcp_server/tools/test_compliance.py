from mcp_server.tools.compliance import check_compliance

result = check_compliance(
    drone_weight_kg=2.0,
    altitude_m=130,
    location="airport",
    has_license=False
)

print(result)
