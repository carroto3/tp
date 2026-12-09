from abc import ABC, abstractmethod


class Pizza:
    def __init__(self):
        self.__dough = None
        self.__sauce = None
        self.__topping = None

    def setDough(self, dough):
        self.__dough = dough

    def setSauce(self, sauce):
        self.__sauce = sauce

    def setTopping(self, topping):
        self.__topping = topping

    def __str__(self):
        return f"Пицца(тесто={self.__dough}, соус={self.__sauce}, начинка={self.__topping})"


class PizzaBuilder(ABC):
    @abstractmethod
    def buildDough(self):
        pass

    @abstractmethod
    def buildSauce(self):
        pass

    @abstractmethod
    def buildTopping(self):
        pass

    @abstractmethod
    def getPizza(self):
        pass


class HawaiianPizzaBuilder(PizzaBuilder):
    def __init__(self):
        self.__pizza = Pizza()

    def buildDough(self):
        self.__pizza.setDough("cross")

    def buildSauce(self):
        self.__pizza.setSauce("mild")

    def buildTopping(self):
        self.__pizza.setTopping("ham+pineapple")

    def getPizza(self):
        return self.__pizza


class PepperoniPizzaBuilder(PizzaBuilder):
    def __init__(self):
        self.__pizza = Pizza()

    def buildDough(self):
        self.__pizza.setDough("thin")

    def buildSauce(self):
        self.__pizza.setSauce("hot")

    def buildTopping(self):
        self.__pizza.setTopping("pepperoni+cheese")

    def getPizza(self):
        return self.__pizza


class PizzaDirector:
    def __init__(self, builder):
        self.__builder = builder

    def constructPizza(self):
        self.__builder.buildDough()
        self.__builder.buildSauce()
        self.__builder.buildTopping()
