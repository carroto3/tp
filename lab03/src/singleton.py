class Singleton:
    __instance = None

    def __init__(self):
        # в Python нет приватных конструкторов, поэтому второй экземпляр отсекаем проверкой
        if Singleton.__instance is not None:
            raise RuntimeError("экземпляр уже создан, используйте getInstance()")
        self.__visits = 0
        Singleton.__instance = self

    @classmethod
    def getInstance(cls):
        if cls.__instance is None:
            cls.__instance = cls()
        return cls.__instance

    def increase(self):
        self.__visits += 1

    def getVisits(self):
        return self.__visits
