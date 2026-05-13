# Файл: MedicineList.py
from GeneralList import GeneralList
from medicine import medicine


class MedicineList(GeneralList):
    def createItem(self, code, name='', group=None, supplier=None,
                   price=0.0, quantity=0, prescription=False):
        if code in self.getCodes():
            print(f'Лекарство с кодом {code} уже существует')
        else:
            med = medicine(code, name, group, supplier, price, quantity, prescription)
            self.appendItem(med)
            return med

    def newItem(self, name='', group=None, supplier=None,
                price=0.0, quantity=0, prescription=False):
        med = medicine(self.getNewCode(), name, group, supplier, price, quantity, prescription)
        self.appendItem(med)
        return med