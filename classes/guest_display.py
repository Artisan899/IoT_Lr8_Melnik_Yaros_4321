import json
import re
from classes.abs_device import Device

class GuestDisplay(Device):
    def __init__(self, device_id, status, location, display_id, table_number,
                 current_order=None, waiter_called=False, is_paid=False, database=None):
        super().__init__(device_id, status, location)
        self.display_id = display_id
        self.table_number = table_number
        self.current_order = current_order
        self.waiter_called = waiter_called
        self.is_paid = is_paid
        self.database = database
        self.waiter_timer = None
        print('Guest_Display is created')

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
            'display_id': self.display_id,
            'table_number': self.table_number,
            'current_order': self.current_order,
            'waiter_called': self.waiter_called,
            'is_paid': self.is_paid
        })

    def show_menu(self):
        print('(Guest_Display) метод show_menu')

    def add_to_order(self, item_id, price):
        print('(Guest_Display) метод add_to_order')

    def call_waiter(self):
        self.waiter_called = True

    def reset_call_waiter(self):
        self.waiter_called = False

    def order_total(self, order_id):
        print('(Guest_Display) метод order_total')

    def payment_status(self, order_id):
        print('(Guest_Display) метод payment_status')

    def update_settings(self, status, location, table_number, current_order, waiter_called, is_paid):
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

        try:
            tn = int(table_number)
            if 1 <= tn <= 10:
                self.table_number = tn
            else:
                errors.append(f"Table Number: Допустимо число от 1 до 10")
        except (ValueError, TypeError):
            errors.append(f"Table Number: Допустимо число от 1 до 10")

        if re.match(r'^\d{3}$', str(current_order)):
            self.current_order = current_order
        else:
            errors.append(f"Current Order: Допустимо трёхзначное число от 001 до 999")

        if str(waiter_called) == "True":
            self.call_waiter()
        elif str(waiter_called) == "False":
            self.reset_call_waiter()
        else:
            errors.append(f"Waiter Called: Допустимо только True или False")

        if str(is_paid) == "True":
            self.is_paid = True
        elif str(is_paid) == "False":
            self.is_paid = False
        else:
            errors.append(f"Is Paid: Допустимо только True или False")

        if errors:
            print(f'[GuestDisplay] Ошибки валидации: {"; ".join(errors)}')
            return False
        else:
            print(f'[GuestDisplay] Настройки обновлены: status={self.status}, '
                  f'location={self.location}, table_number={self.table_number}, '
                  f'current_order={self.current_order}, waiter_called={self.waiter_called}, '
                  f'is_paid={self.is_paid}')
            return True