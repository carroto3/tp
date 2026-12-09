from abc import ABC, abstractmethod


class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass


class FileLogger(Logger):
    def log(self, message):
        print("Запись в файл:", message)


class ConsoleLogger(Logger):
    def log(self, message):
        print("Вывод в консоль:", message)


class LoggerFactory(ABC):
    @abstractmethod
    def createLogger(self):
        pass

    def logMessage(self, message):
        logger = self.createLogger()
        logger.log(message)


class FileLoggerFactory(LoggerFactory):
    def createLogger(self):
        return FileLogger()


class ConsoleLoggerFactory(LoggerFactory):
    def createLogger(self):
        return ConsoleLogger()
