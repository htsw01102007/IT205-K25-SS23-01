import math

def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Tính khoảng cách giữa 2 điểm tọa độ (Kinh độ/Vĩ độ) bằng công thức Haversine.
    Kết quả trả về đơn vị: Kilometers (km).
    """
    r = 6371.0 # Bán kính Trái Đất (km)
    
    # Chuyển đổi sang radians
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    # Tính chênh lệch
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    
    # Công thức Haversine
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    distance = r * c
    return distance