import json

class Database:
    def __init__(self):
        self.tables = {
            "menu": [
                {"name": "Салат Цезарь с курицей", "price": 450, "station": "Холодный цех"},
                {"name": "Стейк Рибай", "price": 1200, "station": "Горячий цех"},
                {"name": "Черный чай", "price": 200, "station": "Бар"}
            ],
            "orders": [],
            "tables": [],
            "payments": [],
            "devices": [],
        }
        self.next_order_id = 1
        print('Database created')

    def connect(self):
        return json.dumps({'tables_count': len(self.tables), 'tables': list(self.tables.keys())})

    def add_order(self, table_number, items_with_qty):
        order = {
            "order_id": self.next_order_id,
            "table_number": table_number,
            "items": [],
            "total_price": 0,
            "status": "none",
            "is_paid": False
        }
        for item in items_with_qty:
            menu_item = self.get_menu_item(item["name"])
            if menu_item:
                qty = item["qty"]
                price = menu_item["price"] * qty
                order["items"].append({
                    "name": item["name"],
                    "qty": qty,
                    "price_per_unit": menu_item["price"],
                    "total": price,
                    "station": menu_item["station"]

                })
                order["total_price"] += price
        self.tables["orders"].append(order)
        self.next_order_id += 1
        print(f'[Database] Добавлен заказ #{order["order_id"]} на сумму {order["total_price"]} руб.')
        return order

    def get_menu_item(self, name):
        for item in self.tables["menu"]:
            if item["name"] == name:
                return item
        return None

    def get_active_orders(self, station=None):
        active = []
        for order in self.tables["orders"]:
            if not order["is_paid"] and order["status"] != "оплачен":
                if station:
                    order_items = [i for i in order["items"] if i["station"] == station]
                    if order_items:
                        order_copy = order.copy()
                        order_copy["items"] = order_items
                        active.append(order_copy)
                else:
                    active.append(order)
        return active

    def pay_order(self, order_id):
        for order in self.tables["orders"]:
            if order["order_id"] == order_id:
                order["is_paid"] = True
                order["status"] = "оплачен"
                print(f'[Database] Заказ #{order_id} оплачен')
                return order
        return None

    def get_order(self, order_id):
        for order in self.tables["orders"]:
            if order["order_id"] == order_id:
                return order
        return None

    def mark_order_served(self, order_id, station):
        for order in self.tables["orders"]:
            if order["order_id"] == order_id and not order["is_paid"]:
                for item in order["items"]:
                    if item["station"] == station:
                        item["served"] = True
                print(f'[Database] Заказ #{order_id} отдан со станции {station}')
                return order
        return None