def classify_alignment(identity):
    if not 0 <= identity <= 100:
        raise ValueError("Identity must be between 0 and 100")

    if identity >= 90:
        return "High"
    elif identity >= 70:
        return "Moderate"
    return "Low"

def calculate_average_identity(results):
    if not results:
        raise ValueError("No alignment results")

    values = [
        result["statistics"]["identity_percentage"]
        for result in results
    ]

    return round(sum(values) / len(values), 2)