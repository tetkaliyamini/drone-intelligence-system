from mcp_server.tools.flight_time import calculate_flight_time

result = calculate_flight_time(
    battery_mah=6000,
    drone_weight_kg=1.5,
    payload_kg=1.0,
    weather="windy"
)

print(result)
