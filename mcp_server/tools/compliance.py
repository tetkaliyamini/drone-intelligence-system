def check_compliance(
    drone_weight_kg: float,
    altitude_m: int,
    location: str,
    has_license: bool
):
    issues = []

    if altitude_m > 120:
        issues.append("Altitude exceeds DGCA limit (120m)")

    if not has_license:
        issues.append("Pilot does not have DGCA certification")

    if location.lower() in ["airport", "military", "border"]:
        issues.append("No-fly zone violation")

    return {
        "compliant": len(issues) == 0,
        "issues": issues if issues else ["Fully compliant"]
    }
