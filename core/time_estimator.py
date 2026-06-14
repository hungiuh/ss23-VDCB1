from datetime import datetime, timedelta

def predict_eta(departure_str: str, distance_km: float, speed: float = 60.0) -> datetime:
    departure_time = datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")
    
    hours_needed = distance_km / speed
    
    return departure_time + timedelta(hours=hours_needed)