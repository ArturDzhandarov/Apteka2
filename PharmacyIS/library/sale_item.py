# Файл: sale_item.py
from general import general


class sale_item(general):
    def __init__(self, code=0, medicine=None, quantity=1, price=0.0):
        general.__init__(self, code, '')
        self.setMedicine(medicine)
        self.setQuantity(quantity)
        self.setPrice(price)

    def setMedicine(self, value):
        self.__medicine = value

    def setQuantity(self, value):
        self.__quantity = value

    def setPrice(self, value):
        self.__price = value

    def getMedicine(self):
        return self.__medicine

    def getQuantity(self):
        return self.__quantity

    def getPrice(self):
        return self.__price