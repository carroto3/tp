from abc import ABC, abstractmethod


class SortingStrategy(ABC):
    @abstractmethod
    def sort(self, array):
        pass


class BubbleSortStrategy(SortingStrategy):
    def sort(self, array):
        print("Сортировка пузырьком")
        for border in range(len(array) - 1, 0, -1):
            for index in range(border):
                if array[index] > array[index + 1]:
                    array[index], array[index + 1] = array[index + 1], array[index]


class QuickSortStrategy(SortingStrategy):
    def sort(self, array):
        print("Быстрая сортировка")
        array[:] = self.__sort(array)

    def __sort(self, array):
        if len(array) <= 1:
            return array
        pivot = array[len(array) // 2]
        less = [element for element in array if element < pivot]
        equal = [element for element in array if element == pivot]
        greater = [element for element in array if element > pivot]
        return self.__sort(less) + equal + self.__sort(greater)


class Sorter:
    def __init__(self):
        self.__strategy = None

    def setStrategy(self, strategy):
        self.__strategy = strategy

    def sortArray(self, array):
        self.__strategy.sort(array)
