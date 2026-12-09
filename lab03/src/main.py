from abstract_factory import Application, MacFactory, WindowsFactory
from builder import HawaiianPizzaBuilder, PepperoniPizzaBuilder, PizzaDirector
from factory_method import ConsoleLoggerFactory, FileLoggerFactory
from singleton import Singleton


def main():
    print("Singleton:")
    first = Singleton.getInstance()
    second = Singleton.getInstance()
    print("Один и тот же объект:", first is second)
    first.increase()
    second.increase()
    print("Счётчик посещений:", first.getVisits())
    try:
        Singleton()
    except RuntimeError:
        print("Повторное создание через конструктор запрещено")

    print("\nFactory method:")
    for factory in (ConsoleLoggerFactory(), FileLoggerFactory()):
        factory.logMessage("сообщение пользователя")

    print("\nAbstract factory:")
    Application(WindowsFactory()).paint()
    Application(MacFactory()).paint()

    print("\nBuilder:")
    hawaiianBuilder = HawaiianPizzaBuilder()
    PizzaDirector(hawaiianBuilder).constructPizza()
    print("Гавайская:", hawaiianBuilder.getPizza())

    pepperoniBuilder = PepperoniPizzaBuilder()
    PizzaDirector(pepperoniBuilder).constructPizza()
    print("Пепперони:", pepperoniBuilder.getPizza())


if __name__ == "__main__":
    main()
