def calculate_arrival_time(distance, speed):
    """Estimate time taken to reach the intersection."""

    if speed <= 0:
        return None

    speed_mps = speed * (1000 / 3600)
    return distance / speed_mps


def analyze_risk(vehicles):
    arrival_times = []

    for vehicle in vehicles:
        eta = calculate_arrival_time(
            vehicle["distance"],
            vehicle["speed"]
        )

        if eta is not None:
            arrival_times.append(eta)

    if len(arrival_times) < 2:
        return {
            "risk_level": "UNKNOWN",
            "message": "Insufficient vehicle data"
        }

    difference = abs(arrival_times[0] - arrival_times[1])

    if difference <= 3:
        risk = "HIGH"
    elif difference <= 6:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "risk_level": risk,
        "arrival_time_difference": round(difference, 2)
    }
