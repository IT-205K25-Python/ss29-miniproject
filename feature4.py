from __init__ import ERROR_LIST
from class_full import BaseDevice

def diagnostic(device):
    if device is None:
        print(ERROR_LIST['ERR-IOT-02'])
        return

    print("\n--- QUY TRÌNH TỰ CHẨN ĐOÁN LỖI KỸ THUẬT ---")

    result = device.run_diagnostic()

    # Hybrid trả tuple, các loại khác trả string
    if isinstance(result, tuple):
        results = list(result)
    else:
        results = [result]

    abnormal = any("Nguy hiểm" in item or "bảo dưỡng" in item for item in results)

    if abnormal:
        print("[Cảnh báo hệ thống]: Thiết bị phát hiện trạng thái bất thường!")
    else:
        print("[Thông báo]: Thiết bị hoạt động ổn định.")

    for item in results:
        print("Kết quả chẩn đoán:", item)

    print(
        f"Định mức chi phí bảo trì hệ thống dự kiến: "
        f"{BaseDevice.base_maintenance_cost:,} VND"
    )
