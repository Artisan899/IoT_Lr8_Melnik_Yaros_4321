import json
import re
from classes.abs_device import Device

class KitchenScreen(Device):
    def __init__(self, device_id, status, location, screen_id, station, orders_queue=None, database=None):
        super().__init__(device_id, status, location)
        self.screen_id = screen_id
        self.station = station
        self.database = database
        self.orders_queue = orders_queue if orders_queue is not None else []
        self.orders_count = len(self.orders_queue)
        print('Kitchen Screen created')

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
        if self.database:
            active_orders = self.database.get_active_orders(self.station)
            items_list = []
            for order in active_orders:
                for item in order["items"]:
                    if item["station"] == self.station:
                        served_mark = " (Отдан)" if item.get("served") else ""
                        items_list.append(f'{item["name"]} x{item["qty"]} (Заказ #{order["order_id"]}){served_mark}')
            self.orders_queue = items_list
            self.orders_count = len(items_list)
        return json.dumps({
            'device_id': self.device_id,
            'status': self.status,
            'location': self.location,
            'screen_id': self.screen_id,
            'station': self.station,
            'orders_count': self.orders_count,
            'orders_queue': self.orders_queue
        })

    def display_orders(self):
        print('(Kitchen Screen) display_orders')

    def mark_completed(self, order_id):
        print('(Kitchen Screen) mark_completed')

    def filter_station(self, station):
        print('(Kitchen Screen) filter_station')

    def reject_order(self, order_id):
        print('(Kitchen Screen) reject_order')

    def set_station(self, station):
        self.station = station

    def set_orders_queue(self, orders_list):
        if isinstance(orders_list, str):
            self.orders_queue = [item.strip() for item in orders_list.split(',') if item.strip()]
        else:
            self.orders_queue = orders_list
        self.orders_count = len(self.orders_queue)

    def update_settings(self, status, location, station, orders_queue):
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

        if re.match(r'^[А-Яа-яЁёa-zA-Z\s\-]+$', str(station)):
            self.set_station(station)
        else:
            errors.append(f"Station: Допустимы только буквы, пробелы и дефис")

        if not orders_queue or str(orders_queue).strip() == "":
            errors.append(f"Orders Queue: Не может быть пустым")
        else:
            items = [item.strip() for item in str(orders_queue).split(',') if item.strip()]
            if len(items) > 100:
                errors.append(f"Orders Queue: Допустимо не более 100 блюд")
            else:
                invalid_items = []
                for item in items:
                    if not re.match(r'^[А-Яа-яЁёa-zA-Z\s\-]+$', item):
                        invalid_items.append(item)
                if invalid_items:
                    errors.append(f"Orders Queue: Допустимы только буквы, пробелы и дефис")
                else:
                    self.set_orders_queue(items)

        if errors:
            print(f'[KitchenScreen] Ошибки валидации: {"; ".join(errors)}')
            return False
        else:
            print(f'[KitchenScreen] Настройки обновлены: status={self.status}, '
                  f'location={self.location}, station={self.station}, '
                  f'orders_count={self.orders_count}, orders_queue={self.orders_queue}')
            return True