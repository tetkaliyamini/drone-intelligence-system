from fastapi import APIRouter
from mcp_server.tools.flight_time import calculate_flight_time
from mcp_server.tools.roi import calculate_roi
from mcp_server.tools.compliance import check_compliance
from mcp_server.tools.drone_selector import recommend_drone

router = APIRouter()

@router.post("/calculate/flight-time")
def flight_time(
    battery_mah: int,
    drone_weight_kg: float,
    payload_kg: float,
    weather: str
):
    return calculate_flight_time(
        battery_mah, drone_weight_kg, payload_kg, weather
    )

@router.post("/calculate/roi")
def roi(
    initial_investment: int,
    monthly_cost: int,
    monthly_revenue: int
):
    return calculate_roi(
        initial_investment, monthly_cost, monthly_revenue
    )

@router.post("/check/compliance")
def compliance(
    drone_weight_kg: float,
    altitude_m: int,
    location: str,
    has_license: bool
):
    return check_compliance(
        drone_weight_kg, altitude_m, location, has_license
    )

@router.post("/recommend/drone")
def recommend(
    budget: int,
    use_case: str,
    payload_required: float
):
    return recommend_drone(
        budget, use_case, payload_required
    )
