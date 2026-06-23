from __init__ import ERROR_LIST

def compare_devices(current_device, devices_list):
    if current_device is None:
        print(ERROR_LIST["ERR-IOT-02"])
        return

    print("\n--- KIỂM KÊ & SO SÁNH TẢI (OPERATOR OVERLOADING) ---")
    print(f"Thiết bị hiện tại (A): {current_device.device_id} (Số giờ chạy: {current_device.operating_hours} giờ)")

    others = [d for d in devices_list if d.device_id != current_device.device_id]
    if not others:
        print("Không có thiết bị đối ứng nào trong hệ thống!")
        return

    print("Danh sách thiết bị khác:")
    for d in others:
        print(f"  {d.device_id} | {d.device_name:<25} | Số giờ: {d.operating_hours} giờ")

    target_id = input("Chọn mã thiết bị đối ứng (B): ").strip()
    device_b = None
    for d in others:
        if d.device_id == target_id:
            device_b = d
            break

    if device_b is None:
        print(ERROR_LIST["ERR-IOT-04"])
        return

    if current_device < device_b:
        print("[Kết quả So sánh (__lt__)]: Hao mòn của thiết bị A ÍT HƠN thiết bị B.")
    elif device_b < current_device:
        print("[Kết quả So sánh (__lt__)]: Hao mòn của thiết bị A NHIỀU HƠN thiết bị B.")
    else:
        print("[Kết quả So sánh (__lt__)]: Hai thiết bị có số giờ vận hành NGANG NHAU.")

    total_hours = current_device + device_b
    print(f"[Kết quả Tổng hợp (__add__)]: Tổng thời gian tải của cả 2 thiết bị là: {total_hours} giờ.")
