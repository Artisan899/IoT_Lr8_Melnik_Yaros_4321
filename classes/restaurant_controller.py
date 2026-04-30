import json

class RestaurantController:
    def __init__(self, database=None):
        self.devices = []
        self.orders = []
        self.menu = None
        self.database = database
        self.value = 0
        print('Restaurant Controller created')

    def connect(self):
        self.emulate()
        return json.dumps({
            'devices_count': self.value,
            'database_connected': self.database is not None
        })

    def emulate(self):
        self.value = len(self.devices)