import pymongo
import datetime

class Logger:
    def __init__(self, db_name):
        self.client = pymongo.MongoClient('mongodb://localhost:27017/')
        self.db = self.client[db_name]

    def log_order(self, order_id, table_number, items, total_price):
        self.db['orders_log'].insert_one({
            'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'order_id': order_id,
            'table_number': table_number,
            'items': items,
            'total_price': total_price
        })
        print(f'[Logger] Заказ #{order_id} записан в orders_log')

    def log_payment(self, order_id, total_price):
        self.db['payments_log'].insert_one({
            'timestamp': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'order_id': order_id,
            'total_price': total_price
        })
        print(f'[Logger] Оплата заказа #{order_id} записана в payments_log')

    def avg_order_price(self):
        cursor = self.db['orders_log'].find()
        prices = []
        for elem in cursor:
            prices.append(elem['total_price'])
        if prices:
            return round(sum(prices) / len(prices), 1)
        return 0

    def max_order_price(self):
        cursor = self.db['orders_log'].find()
        prices = []
        for elem in cursor:
            prices.append(elem['total_price'])
        if prices:
            return max(prices)
        return 0