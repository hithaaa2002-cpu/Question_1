from abc import ABC, abstractmethod

class Device(ABC):
    def __init__(self):
        self.is_on=False

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    def is_on(self):
        return self.is_on
    
class Motor(Device):
    def start(self):
        if not self.is_on:
            self.is_on=True
            print('Motor has started')

    def stop(self):
        if self.is_on:
            self.is_on=False
            print('Motor has stopped')

class Light(Device):
    def start(self):
        if not self.is_on:
            self.is_on=True
            print('Light switched on')

    def stop(self):
        if self.is_on:
            self.is_on=False
            print('Light switched off')

class Controller:
    def operate(self, device:Device):
        device.start()
        device.stop()

if __name__ == '__main__':
    motor=Motor()
    light=Light()

    motor_controller=Controller()
    light_controller=Controller()
    motor_controller.operate(motor)
    light_controller.operate(light)