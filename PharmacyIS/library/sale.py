# Файл: sale.py
from general import general
from datetime import datetime


class sale(general):
    def __init__(self, code=0, customer=None, date=None):
        general.__init__(self, code, '')
        self.setCustomer(customer)
        self.setDate(date if date else datetime.now())
        self.__items = []  # Список позиций чека

    def setCustomer(self, value):
        self.__customer = value

    def setDate(self, value):
        self.__date = value

    def getCustomer(self):
        return self.__customer

    def getDate(self):
        return self.__date

    def getItems(self):
        return self.__items

    def addItem(self, item):
        self.__items.append(item)

    def getTotalSum(self):
        return sum(item.getPrice() * item.getQuantity() for item in self.__items)