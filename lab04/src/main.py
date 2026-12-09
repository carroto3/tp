from chain_of_responsibility import (
    ConcreteHandlerA,
    ConcreteHandlerB,
    Request,
    RequestType,
)
from iterator import ArrayIterator
from strategy import BubbleSortStrategy, QuickSortStrategy, Sorter


def main():
    print("Strategy:")
    sorter = Sorter()

    bubble = [5, 3, 8, 4, 2]
    sorter.setStrategy(BubbleSortStrategy())
    sorter.sortArray(bubble)
    print("После пузырьковой сортировки:", bubble)

    quick = [5, 3, 8, 4, 2]
    sorter.setStrategy(QuickSortStrategy())
    sorter.sortArray(quick)
    print("После быстрой сортировки:", quick)

    print("\nResponsibility chain:")
    handlerA = ConcreteHandlerA()
    handlerB = ConcreteHandlerB()
    handlerA.setNextHandler(handlerB)
    handlerA.handleRequest(Request(RequestType.TYPE_A))
    handlerA.handleRequest(Request(RequestType.TYPE_B))

    print("\nIterator:")
    iterator = ArrayIterator(["первый", "второй", "третий"])
    while iterator.hasNext():
        print("Элемент:", iterator.next())
    try:
        iterator.next()
    except IndexError:
        print("Итератор исчерпан")


if __name__ == "__main__":
    main()
