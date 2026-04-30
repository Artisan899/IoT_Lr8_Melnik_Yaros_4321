import json
import re
from classes.abs_device import Device

class ClimateController(Device):
    def __init__(self, device_id, status, location, controller_id, zone,
                 current_temp=15.5, target_temp=18.5, mode="Normal"):
        super().__init__(device_id, status, location)
        self.controller_id = controller_id
        self.zone = zone
        self.current_temp = current_temp
        self.target_temp = target_temp
        self.mode = mode
        print('Climate Controller created')

    def turn_on(self):
        self.status = "Вкл"

    def turn_off(self):
        self.status = "Выкл"

    def stop(self):
        self.status = "Остановлен"

    def get_status(self):
        return self.status

    def connect(self):
        super().connect()
        return json.dumps({
            'device_id': self.device_id,
            'status': self.status,
            'location': self.location,
            'controller_id': self.controller_id,
            'zone': self.zone,
            'current_temp': self.current_temp,
            'target_temp': self.target_temp,
            'mode': self.mode
        })

    def set_temp(self, temp):
        self.target_temp = temp

    def switch_mode(self, mode):
        self.mode = mode

    def update_settings(self, status, location, zone, target_temp, mode):
        errors = []

        allowed_statuses = ["Вкл", "Выкл", "Остановлен"]
        if status in allowed_statuses:
            if status == "Вкл":
                self.turn_on()
            elif status == "Выкл":
                self.turn_off()
            elif status == "Остановлен":
                self.stop()
        else:
            errors.append(f"Status: Допустимо только {allowed_statuses}")

        if re.match(r'^[А-Яа-яЁёa-zA-Z\s\-]+$', location):
            self.location = location
        else:
            errors.append(f"Location: Допустимы только буквы, пробелы и дефис")

        if re.match(r'^[А-Яа-яЁёa-zA-Z0-9\s\-]+$', zone):
            self.zone = zone
        else:
            errors.append(f"Zone: Допустимы буквы, цифры, пробелы и дефис")

        try:
            temp = float(target_temp)
            if 2.0 <= temp <= 35.0:
                self.set_temp(temp)
            else:
                errors.append(f"Target temp:  Вне диапазона 2.0 - 35.0")
        except (ValueError, TypeError):
            errors.append(f"Target temp: не является числом")

        allowed_modes = ["Lite", "Normal", "Intensive"]
        if mode in allowed_modes:
            self.switch_mode(mode)
        else:
            errors.append(f"Mode: Допустимо только  {allowed_modes}")

        if errors:
            print(f'[ClimateController] Ошибки валидации: {"; ".join(errors)}')
            return False
        else:
            print(f'[ClimateController] Настройки обновлены: status={self.status}, '
                  f'location={self.location}, zone={self.zone}, '
                  f'target_temp={self.target_temp}, mode={self.mode}')
            return True