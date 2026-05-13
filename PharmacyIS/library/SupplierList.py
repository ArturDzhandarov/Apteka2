# Файл: SupplierList.py
from GeneralList import GeneralList
from supplier import supplier


class SupplierList(GeneralList):
    def createItem(self, code, name='', address='', phone=''):
        if code in self.getCodes():
            print(f'Поставщик с кодом {code} уже существует')
        else:
            s = supplier(code, name, address, phone)
            self.appendItem(s)
            return s

    def newItem(self, name='', address='', phone=''):
        s = supplier(self.getNewCode(), name, address, phone)
        self.appendItem(s)
        return s