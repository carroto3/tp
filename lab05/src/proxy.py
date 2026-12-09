from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def query(self, sql):
        pass


class RealDatabase(Database):
    def query(self, sql):
        print("Выполняется запрос:", sql)


class DatabaseProxy(Database):
    def __init__(self, hasAccess):
        self.__realDatabase = RealDatabase()
        self.__hasAccess = hasAccess

    def query(self, sql):
        if self.__hasAccess:
            self.__realDatabase.query(sql)
        else:
            print("Доступ запрещён, запрос не выполнен")
