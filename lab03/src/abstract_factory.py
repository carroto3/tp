from abc import ABC, abstractmethod


class Button(ABC):
    @abstractmethod
    def paint(self):
        pass


class WindowsButton(Button):
    def paint(self):
        print("Создана кнопка Windows")


class MacButton(Button):
    def paint(self):
        print("Создана кнопка Mac")


class Checkbox(ABC):
    @abstractmethod
    def paint(self):
        pass


class WindowsCheckbox(Checkbox):
    def paint(self):
        print("Создан чекбокс Windows")


class MacCheckbox(Checkbox):
    def paint(self):
        print("Создан чекбокс Mac")


class GUIFactory(ABC):
    @abstractmethod
    def createButton(self):
        pass

    @abstractmethod
    def createCheckbox(self):
        pass


class WindowsFactory(GUIFactory):
    def createButton(self):
        return WindowsButton()

    def createCheckbox(self):
        return WindowsCheckbox()


class MacFactory(GUIFactory):
    def createButton(self):
        return MacButton()

    def createCheckbox(self):
        return MacCheckbox()


class Application:
    def __init__(self, factory):
        self.__button = factory.createButton()
        self.__checkbox = factory.createCheckbox()

    def paint(self):
        self.__button.paint()
        self.__checkbox.paint()
