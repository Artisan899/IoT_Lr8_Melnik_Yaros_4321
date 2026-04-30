import random
import json

class Order:
    def __init__(self, order_id, table_number, items=None, total_price=0.0, status='not ready'):
        self.order_id = order_id
        self.table_number = table_number
        self.items = items if items is not None else []
        self.total_price = total_price
        self.status = status
        self.value = total_price
        print('Order is created')

    def connect(self):
        self.emulate()
        print(f'Order {self.order_id}, total={self.value}')
        return json.dumps({'order_id': self.order_id, 'total_price': self.value})

