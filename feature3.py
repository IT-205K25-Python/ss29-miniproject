from __init__ import ERROR_LIST
from class_full import BaseDevice, ProductionRobot, ThermalSensor

def checkin(current_device: BaseDevice):
    if current_device is None:
        print(ERROR_LIST["ERR-IOT-02"])
        return

    print("\n--- GHI NHẬN SỐ LIỆU VẬN HÀNH ---")

    while True:
        raw = input("Nhập số giờ chạy mới phát sinh: ").strip()
        try:
            hours = float(raw)
            if hours <= 0:
                raise ValueError
            break
        except ValueError:
            print(ERROR_LIST["ERR-IOT-03"])

    current_device._add_hours(hours)

    # update_metrics tính đa hình
    current_device.update_metrics()
    # track_performance tính đa hình
    result = current_device.track_performance()

    print(f"[Thành công]: Đã cập nhật số liệu vận hành.")
    print(f"Tổng số giờ chạy tích lũy: {current_device.operating_hours} giờ.")

    # Hybrid trả tuple nên xử lý tuple để lấy dữ liệu in ra kết quả phù hợp
    if isinstance(result, tuple):
        oee, thermal = result
        print(f"Chỉ số OEE: {oee * 100:.1f}%")
        print(f"Biên độ nhiệt so với ngưỡng: {thermal:+.1f} độ C")
    # Robot trả về hiệu suất OEE
    elif isinstance(current_device, ProductionRobot):
        print(f"Chỉ số hiệu suất thiết bị tổng thể (OEE): {result * 100:.1f}%")
    # Thermal sensor trả về nhiệt độ
    else:
        print(f"Biên độ nhiệt so với ngưỡng an toàn: {result:+.1f} độ C")
