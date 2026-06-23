from __future__ import annotations
from abc import ABC, abstractmethod

class BaseDevice(ABC):
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000
    
    def __init__(self, device_id, device_name):
        self.device_id = self.validate_device_code(device_id)
        self.device_name = device_name
        self.__operating_hours = 0
        
    @property
    def operating_hours(self):
        return self.__operating_hours

    @property
    def device_name(self):
        return self.__device_name

    @device_name.setter
    def device_name(self, value):
        self.__device_name = value.strip().upper()
    
    @abstractmethod
    def track_performance(self):
        pass
    
    @abstractmethod
    def run_diagnostic(self):
        pass
    
    def validate_device_code(self, device_code: str):
        if not device_code.startswith("IOT"):
            raise ValueError("Mã thiết bị phải bắt đầu từ IOT")
        if len(device_code) != 10:
            raise ValueError("Mã thiết bị phải đủ 10 ký tự")
        return device_code

    def _add_hours(self, hours):
        self.__operating_hours += hours

    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost = new_cost
    
    def __add__(self, other: BaseDevice):
        return self.operating_hours + other.operating_hours
    
    def __lt__(self, other: BaseDevice):
        return self.operating_hours < other.operating_hours


class ProductionRobot(BaseDevice):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.completed_products = 0

    def update_metrics(self):
        while True:
            raw = input("Nhập số lượng sản phẩm hoàn thành mới bổ sung: ").strip()
            try:
                count = int(raw)
                if count < 0:
                    raise ValueError
                break
            except ValueError:
                print("[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")
        self.completed_products += count
        
    def track_performance(self):
        if self.operating_hours == 0:
            return 0.0
        return self.completed_products / (self.operating_hours * 50)
         
    def run_diagnostic(self):
        if self.completed_products > 10000:
            return "Cảnh báo: Hệ thống cần bảo dưỡng cơ khí"
        return "Thiết bị hoạt động ổn định."


class ThermalSensor(BaseDevice):
    def __init__(self, current_temperature, safety_threshold, **kwargs):
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold
        super().__init__(**kwargs)

    def update_metrics(self):
        while True:
            raw = input("Nhập nhiệt độ hiện tại mới: ").strip()
            try:
                temp = float(raw)
                break
            except ValueError:
                print("[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")
        self.current_temperature = temp
        
    def track_performance(self):
        return self.current_temperature - self.safety_threshold
    
    def run_diagnostic(self):
        if self.current_temperature > self.safety_threshold:
            return (
                f"Nguy hiểm: Vượt ngưỡng nhiệt! "
                f"(Nhiệt độ hiện tại: {self.current_temperature} độ C / "
                f"Ngưỡng an toàn: {self.safety_threshold} độ C)"
            )
        return "Thiết bị hoạt động ổn định."


class HybridSmartActuator(ProductionRobot, ThermalSensor):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
    def track_performance(self):
        return ProductionRobot.track_performance(self), ThermalSensor.track_performance(self)
    
    def run_diagnostic(self):
        return ProductionRobot.run_diagnostic(self), ThermalSensor.run_diagnostic(self)

    def update_metrics(self):
        ProductionRobot.update_metrics(self)
        ThermalSensor.update_metrics(self)
