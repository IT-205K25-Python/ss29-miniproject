from __init__ import ERROR_LIST
from feature1 import register_device
from feature2 import view_device_info
from feature3 import checkin
from feature4 import diagnostic
from feature5 import compare_devices
from feature6 import export_data

devices_list = []
current_device = None

while True:
    print("RIKKEI SMART FACTORY IOT SIMULATOR".center(67, "="))
    print("1. Đăng ký & Khởi tạo thiết bị IoT mới")
    print("2. Xem thông tin thiết bị & Thứ tự kế thừa (MRO)")
    print("3. Check-in giờ vận hành & Cập nhật chỉ số hiệu suất (Đa hình)")
    print("4. Thực thi quy trình tự chẩn đoán kỹ thuật (Diagnostic)")
    print("5. Cộng gộp thời gian tải & So sánh hao mòn (Operator Overloading)")
    print("6. Xuất dữ liệu vận hành ra Cổng ngoại vi (Duck Typing)")
    print("7. Thoát chương trình")
    print("="*67)

    choice = input("Chọn chức năng (1-7): ").strip()

    match choice:
        case '1':
            new_device = register_device(devices_list)
            if new_device is not None:
                current_device = new_device
        case '2':
            view_device_info(current_device)
        case '3':
            checkin(current_device)
        case '4':
            diagnostic(current_device)
        case '5':
            compare_devices(current_device, devices_list)
        case '6':
            export_data(current_device)
        case '7':
            print("Cảm ơn bạn đã sử dụng hệ thống Quản lý Thiết bị Rikkei Smart Factory IoT Pro!")
            print(devices_list)
            break
        case _:
            print(ERROR_LIST["ERR-IOT-06"])
