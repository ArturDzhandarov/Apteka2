# Файл: CustomerList.py
from GeneralList import GeneralList
from customer import customer


class CustomerList(GeneralList):
    def createItem(self, code, surname='', name='', secname='', phone=''):
        if code in self.getCodes():
            print(f'Покупатель с кодом {code} уже существует')
        else:
            cust = customer(code, surname, name, secname, phone)
            self.appendItem(cust)
            return cust

    def newItem(self, surname='', name='', secname='', phone=''):
        cust = customer(self.getNewCode(), surname, name, secname, phone)
        self.appendItem(cust)
        return cust