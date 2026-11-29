from abc import ABC, abstractmethod


class SmartDevice(ABC):
    def __init__(self, device_name: str):
        self.device_name = device_name
        self._is_on = False
    
    def turn_on(self):
        self._is_on = True
    
    def turn_off(self):
        self._is_on = False
    
    @property
    @abstractmethod
    def status_report(self) -> str:
        pass

class SmartLight(SmartDevice):
    def __init__(self, device_name: str, brightness: int = 100):
        super().__init__(device_name)
        self._brightness = 0
        self.set_brightness(brightness)
    
    def set_brightness(self, value: int):
        if not 0 <= value <= 100:
            raise ValueError("Яркость от 0 до 100")
        self._brightness = value
        print(f"{self.device_name}: яркость = {value}")
    
    @property
    def status_report(self) -> str:
        state = "включено" if self._is_on else "выключено"
        return ("{self.device_name}': {state},"
                f"яркость = {self._brightness}%")


class SmartThermostat(SmartDevice):
    def __init__(self, device_name: str, target_temp: float = 22.0):
        super().__init__(device_name)
        self.target_temp = target_temp
    
    @property
    def status_report(self) -> str:
        state = "включён" if self._is_on else "выключен"
        return (f"Термостат '{self.device_name}': {state}, "
                f"целевая температура = {self.target_temp}°C")


class SmartLock(SmartDevice):
    def __init__(self, device_name: str):
        super().__init__(device_name)
        self._is_locked = True
    
    def turn_on(self):
        self._is_locked = False
        self._is_on = True
        print(f"{self.device_name}: дверь открыта")
    
    def turn_off(self):
        self._is_locked = True
        self._is_on = False
        print(f"{self.device_name}: дверь закрыта")
    
    @property
    def status_report(self) -> str:
        state = "заблокирована" if self._is_locked else "разблокирована"
        return f"Замок '{self.device_name}': дверь {state}"


class SmartHomeHub:
    
    def __init__(self):
        self._devices: list[SmartDevice] = []
    
    def add_device(self, device: SmartDevice):
        self._devices.append(device)
    
    def turn_all_on(self):
        for device in self._devices:
            device.turn_on()
    
    def turn_all_off(self):
        for device in self._devices:
            device.turn_off()
    
    def report(self):
        print("Состояние устройств:")
        for device in self._devices:
            print(device.status_report)
