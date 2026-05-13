# Файл: supplier.py
from general import general


class supplier(general):
    def __init__(self, code=0, name='', address='', phone=''):
        general.__init__(self, code, name)
        self.setAddress(address)
        self.setPhone(phone)

    def setAddress(self, value):
        self.__address = value

    def setPhone(self, value):
        self.__phone = value

    def getAddress(self):
        return self.__address

    def getPhone(self):
        return self.__phone