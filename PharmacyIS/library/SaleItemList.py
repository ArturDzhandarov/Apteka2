# Файл: SaleItemList.py
from GeneralList import GeneralList
from sale_item import sale_item


class SaleItemList(GeneralList):
    def createItem(self, code, medicine=None, quantity=1, price=0.0):
        if code in self.getCodes():
            print(f'Позиция с кодом {code} уже существует')
        else:
            item = sale_item(code, medicine, quantity, price)
            self.appendItem(item)
            return item

    def newItem(self, medicine=None, quantity=1, price=0.0):
        item = sale_item(self.getNewCode(), medicine, quantity, price)
        self.appendItem(item)
        return item