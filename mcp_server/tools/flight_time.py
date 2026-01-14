def calculate_flight_time(
    battery_mah: int,
    drone_weight_kg: float,
    payload_kg: float,
    weather: str
):
    """
    Simple flight time estimation logic
    """

    base_consumption = (drone_weight_kg + payload_kg) * 10
    battery_capacity = battery_mah / 1000  # convert to Ah

    weather_factor = 1.0
    if weather.lower() == "windy":
        weather_factor = 0.8
    elif weather.lower() == "rainy":
        weather_factor = 0.7

    flight_time = (battery_capacity * 60 / base_consumption) * weather_factor

    return {
        "estimated_flight_time_min": round(flight_time, 2),
        "range_km": round(flight_time * 0.5, 2),
        "recommendation": "Reduce payload for longer flight time"
        if payload_kg > 1 else "Flight parameters are optimal"
    }
