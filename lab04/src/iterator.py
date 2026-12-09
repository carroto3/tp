from abc import ABC, abstractmethod


class Iterator(ABC):
    @abstractmethod
    def hasNext(self):
        pass

    @abstractmethod
    def next(self):
        pass


class ArrayIterator(Iterator):
    def __init__(self, elements):
        self.__elements = elements
        self.__position = 0

    def hasNext(self):
        return self.__position < len(self.__elements)

    # next(), а не __next__, чтобы пример совпадал с лекцией
    def next(self):
        if not self.hasNext():
            raise IndexError("элементы закончились")
        element = self.__elements[self.__position]
        self.__position += 1
        return element
