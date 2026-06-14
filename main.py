from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

shipments = [
    {
        "id": "TRK-001", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 10.8231, "to_lon": 106.6297, 
        "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 16.0544, "to_lon": 108.2022, 
        "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"
    },
]

def run_logistics_system():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    
    create_log_dir("logs")
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")

    for shipment in shipments:
        shipment_id = shipment["id"]
        
        distance = calculate_distance(
            shipment["from_lat"], shipment["from_lon"],
            shipment["to_lat"], shipment["to_lon"]
        )
        
        eta = predict_eta(shipment["depart"], distance, speed=60.0)
        
        deadline_time = datetime.strptime(shipment["deadline"], "%Y-%m-%d %H:%M:%S")
        
        if eta <= deadline_time:
            status = "AN TOÀN (Kịp tiến độ trước deadline)"
        else:
            deadline_hour = deadline_time.strftime("%H:%M:%S")
            status = f"CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_hour})"
            
        print(f"[CHUYẾN XE {shipment_id}]")
        print(f"  Khoảng cách vận chuyển: {distance:.2f} km")
        print(f"  Thời gian khởi hành: {shipment['depart']}")
        print(f"  Dự kiến cập bến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Trạng thái: {status}\n")
        

if __name__ == "__main__":
    run_logistics_system()