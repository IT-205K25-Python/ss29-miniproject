from __init__ import ERROR_LIST

class MQTTEngineGateway:
    def process_stream(self, device):
        print(f"[Hệ thống MQTT Engine]: Đang khởi tạo băng thông kết nối dữ liệu IoT...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(f"Dữ liệu của thiết bị {device.device_id} đã được đóng gói và xuất chuỗi luồng thành công.")


class ERPReportGateway:
    def process_stream(self, device):
        print(f"[Hệ thống ERP Report]: Đang kết nối vào cơ sở dữ liệu hoạch định tài nguyên...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(f"Dữ liệu của thiết bị {device.device_id} đã được đồng bộ vào hệ thống ERP thành công.")


def export_telemetry_data(data_gateway, device_object):
    try:
        data_gateway.process_stream(device_object)
    except AttributeError:
        print(ERROR_LIST["ERR-IOT-05"])


def export_data(current_device):
    if current_device is None:
        print(ERROR_LIST["ERR-IOT-02"])
        return

    print("\n--- XUẤT DỮ LIỆU VẬN HÀNH RA CỔNG NGOẠI VI ---")
    print("1. Xuất dữ liệu qua cổng MQTT (Cloud Stream)")
    print("2. Đồng bộ số liệu vào hệ thống quản trị ERP")
    choice = input("Chọn cổng kết nối ngoại vi (1-2): ").strip()

    match choice:
        case "1":
            gateway = MQTTEngineGateway()
        case "2":
            gateway = ERPReportGateway()
        case _:
            print(ERROR_LIST["ERR-IOT-06"])
            return

    export_telemetry_data(gateway, current_device)
