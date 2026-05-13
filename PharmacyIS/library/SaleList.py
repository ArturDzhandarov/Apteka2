# Файл: SaleList.py
from GeneralList import GeneralList
from sale import sale


class SaleList(GeneralList):
    def createItem(self, code, customer=None, date=None):
        if code in self.getCodes():
            print(f'Продажа с кодом {code} уже существует')
        else:
            s = sale(code, customer, date)
            self.appendItem(s)
            return s

    def newItem(self, customer=None, date=None):
        s = sale(self.getNewCode(), customer, date)
        self.appendItem(s)
        return s