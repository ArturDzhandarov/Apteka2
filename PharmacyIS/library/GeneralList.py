# Файл: GeneralList.py
from general import general


class GeneralList:
    def __init__(self):
        self.__list = []

    def clear(self):
        self.__list = []

    def findByCode(self, code):
        for obj in self.__list:
            if obj.getCode() == code:
                return obj
        return None

    def getNewCode(self):
        codes = self.getCodes()
        if codes:
            return max(codes) + 1
        else:
            return 1

    def getCodes(self):
        return [obj.getCode() for obj in self.__list]

    def getItems(self):
        return [obj for obj in self.__list]

    def appendItem(self, value):
        if isinstance(value, general):
            self.__list.append(value)

    def removeItem(self, value):
        if isinstance(value, int):
            obj = self.findByCode(value)
            if obj:
                self.__list.remove(obj)
        elif isinstance(value, general):
            if value in self.__list:
                self.__list.remove(value)