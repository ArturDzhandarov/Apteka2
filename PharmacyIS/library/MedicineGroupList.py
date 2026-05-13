# Файл: MedicineGroupList.py
from GeneralList import GeneralList
from medicine_group import medicine_group


class MedicineGroupList(GeneralList):
    def createItem(self, code, name=''):
        if code in self.getCodes():
            print(f'Группа с кодом {code} уже существует')
        else:
            gr = medicine_group(code, name)
            self.appendItem(gr)
            return gr

    def newItem(self, name=''):
        gr = medicine_group(self.getNewCode(), name)
        self.appendItem(gr)
        return gr