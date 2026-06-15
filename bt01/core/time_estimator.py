from datetime import datetime, timedelta

def predict_eta(departure_str: str, distance_km: float, speed: float = 60.0) -> datetime:
    """
    Tính toán thời gian dự kiến cập bến (ETA).
    """
    # Ép kiểu chuỗi sang đối tượng datetime
    dep_time = datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")
    
    # Tính tổng số giờ cần thiết
    hours_needed = distance_km / speed
    
    # Cộng khoảng thời gian vào thời điểm xuất phát
    eta = dep_time + timedelta(hours=hours_needed)
    return eta