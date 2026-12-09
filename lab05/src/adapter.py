from abc import ABC, abstractmethod


class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass


class ExternalLogger:
    def logMessage(self, message):
        print("Внешний лог:", message)


class LoggerAdapter(Logger):
    def __init__(self, externalLogger):
        self.__externalLogger = externalLogger

    def log(self, message):
        self.__externalLogger.logMessage(message)
