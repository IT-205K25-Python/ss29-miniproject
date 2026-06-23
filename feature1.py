from class_full import ProductionRobot, ThermalSensor, HybridSmartActuator

def register_device(devices_list):
    print("\n--- ĐĂNG KÝ THIẾT BỊ IOT MỚI ---")
    print("1. Production Robot (Robot sản xuất lắp ráp)")
    print("2. Thermal Sensor (Cảm biến nhiệt độ)")
    print("3. Hybrid Smart Actuator (Thiết bị truyền động lai)")

    try:
        choice = int(input("Chọn phân loại thiết bị (1-3): "))

        device_id = input("Nhập mã thiết bị 10 ký tự: ")
        device_name = input("Nhập tên thiết bị: ")

        match choice:
            case 1:
                device = ProductionRobot(
                    device_id=device_id,
                    device_name=device_name
                )
                devices_list.append(device)
                print("\n[Thành công]: Đăng ký Robot sản xuất thành công!")
                print(f"Tên thiết bị: {device.device_name}")
                return device

            case 2:
                current_temperature = float(input("Nhập nhiệt độ hiện tại: "))
                safety_threshold = float(input("Nhập ngưỡng an toàn: "))
                device = ThermalSensor(
                    device_id=device_id,
                    device_name=device_name,
                    current_temperature=current_temperature,
                    safety_threshold=safety_threshold
                )
                devices_list.append(device)
                print("\n[Thành công]: Đăng ký Cảm biến thành công!")
                print(f"Tên thiết bị: {device.device_name}")
                return device

            case 3:
                current_temperature = float(input("Nhập nhiệt độ hiện tại: "))
                safety_threshold = float(input("Nhập ngưỡng an toàn: "))
                device = HybridSmartActuator(
                    device_id=device_id,
                    device_name=device_name,
                    current_temperature=current_temperature,
                    safety_threshold=safety_threshold
                )
                devices_list.append(device)
                print("\n[Thành công]: Đăng ký Hybrid thành công!")
                print(f"Tên thiết bị: {device.device_name}")
                return device

            case _:
                print("Lựa chọn không hợp lệ!")
                return None

    except ValueError as e:
        print(
            "[Lỗi] (ERR-IOT-01): Mã thiết bị không hợp lệ! "
            "Phải gồm đúng 10 ký tự và bắt đầu bằng tiền tố quy định."
        )
        return None
