from abc import ABC, abstractmethod


class Device(ABC):
    @abstractmethod
    def print(self, data):
        pass


class Monitor(Device):
    def print(self, data):
        print("Вывод на монитор:", data)


class Printer(Device):
    def print(self, data):
        print("Печать на бумаге:", data)


class Output(ABC):
    def __init__(self, device):
        self._device = device

    @abstractmethod
    def render(self, data):
        pass


class TextOutput(Output):
    def render(self, data):
        self._device.print("Текст: " + data)


class ImageOutput(Output):
    def render(self, data):
        self._device.print("Изображение: [двоичные данные: " + data + "]")
