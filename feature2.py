from __init__ import ERROR_LIST
from class_full import ProductionRobot, ThermalSensor, HybridSmartActuator

def view_device_info(current_device):
    if current_device is None:
        print(ERROR_LIST["ERR-IOT-02"])
        return

    print("\n" + "="*50)
    print("       THÔNG TIN THIẾT BỊ HIỆN TẠI")
    print("="*50)
    print(f"  Loại thiết bị   : {type(current_device).__name__}")
    print(f"  Nhà máy         : {current_device.factory_name}")
    print(f"  Mã thiết bị     : {current_device.device_id}")
    print(f"  Tên thiết bị    : {current_device.device_name}")
    print(f"  Số giờ vận hành : {current_device.operating_hours} giờ")

    if isinstance(current_device, ProductionRobot):
        print(f"  Sản phẩm hoàn thành: {current_device.completed_products} sản phẩm")
    if isinstance(current_device, ThermalSensor):
        print(f"  Nhiệt độ hiện tại: {current_device.current_temperature} độ C")

    print("\n--- [Hệ thống MRO] ---")
    mro_names = [cls.__name__ for cls in type(current_device).__mro__]
    print("  " + " -> ".join(mro_names))
    print("="*50 + "\n")
