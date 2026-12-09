from abc import ABC, abstractmethod
from enum import Enum


class RequestType(Enum):
    TYPE_A = "A"
    TYPE_B = "B"


class Request:
    def __init__(self, requestType):
        self.__type = requestType

    def getType(self):
        return self.__type


class Handler(ABC):
    def __init__(self):
        self.__next = None

    def setNextHandler(self, nextHandler):
        self.__next = nextHandler

    def handleNext(self, request):
        if self.__next is not None:
            self.__next.handleRequest(request)

    @abstractmethod
    def handleRequest(self, request):
        pass


class ConcreteHandlerA(Handler):
    def handleRequest(self, request):
        if request.getType() == RequestType.TYPE_A:
            print("Обработчик A обработал запрос типа A")
        else:
            self.handleNext(request)


class ConcreteHandlerB(Handler):
    def handleRequest(self, request):
        if request.getType() == RequestType.TYPE_B:
            print("Обработчик B обработал запрос типа B")
        else:
            self.handleNext(request)
