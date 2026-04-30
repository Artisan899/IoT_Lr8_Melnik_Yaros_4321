import abc

class Device(abc.ABC):
    def __init__(self, device_id, status, location):
        self.device_id = device_id
        self.status = status
        self.location = location
        print('Device is created!')
    @abc.abstractmethod
    def turn_on(self):
        pass

    def turn_off(self):
        pass

    def get_status(self):
        pass

    def connect(self, *args):
        print('Connection start')

