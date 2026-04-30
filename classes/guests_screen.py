import json
import re
from classes.abs_device import Device

class GuestsScreen(Device):
    def __init__(self, device_id, status, location, screen_id, occupied_tables=2):
        super().__init__(device_id, status, location)
        self.screen_id = screen_id
        self.occupied_tables = occupied_tables
        self.free_tables = 10 - occupied_tables
        self.all_tables = {i: "свободен" for i in range(1, 11)}
        for i in range(1, occupied_tables + 1):
            self.all_tables[i] = "занят"
        print('GuestsScreen is created')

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
            'screen_id': self.screen_id,
            'occupied_tables': self.occupied_tables,
            'free_tables': self.free_tables,
            'all_tables': self.all_tables
        })

    def show_wait_time(self):
        print('GuestsScreen is showing waiting time')

    def show_map(self):
        print('GuestsScreen is showing map')

    def show_exits(self):
        print('GuestsScreen is showing exits')

    def set_occupied_tables(self, count):
        self.occupied_tables = int(count)
        self.free_tables = 10 - self.occupied_tables

    def occupy_table(self, table_number):
        if self.all_tables[table_number] == "занят":
            return False
        self.all_tables[table_number] = "занят"
        self.occupied_tables += 1
        self.free_tables = 10 - self.occupied_tables
        return True

    def free_table(self, table_number):
        if self.all_tables[table_number] == "свободен":
            return False
        self.all_tables[table_number] = "свободен"
        self.occupied_tables -= 1
        self.free_tables = 10 - self.occupied_tables
        return True

    def get_free_tables_list(self):
        return [t for t, status in self.all_tables.items() if status == "свободен"]

    def get_occupied_tables_list(self):
        return [t for t, status in self.all_tables.items() if status == "занят"]

    def update_settings(self, status, location):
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

        if re.match(r'^[А-Яа-яЁёa-zA-Z\s\-]+$', str(location)):
            self.location = location
        else:
            errors.append(f"Location: Допустимы только буквы, пробелы и дефис")

        if errors:
            print(f'[GuestsScreen] Ошибки валидации: {"; ".join(errors)}')
            return False
        else:
            print(f'[GuestsScreen] Настройки обновлены: status={self.status}, '
                  f'location={self.location}')
            return True