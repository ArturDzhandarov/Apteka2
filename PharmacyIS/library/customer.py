# Файл: customer.py
from general import general


class customer(general):
    def __init__(self, code=0, surname='', name='', secname='', phone=''):
        general.__init__(self, code, name)
        self.setSurname(surname)
        self.setSecname(secname)
        self.setPhone(phone)

    def setSurname(self, value):
        self.__surname = value

    def setSecname(self, value):
        self.__secname = value

    def setPhone(self, value):
        self.__phone = value

    def getSurname(self):
        return self.__surname

    def getSecname(self):
        return self.__secname

    def getPhone(self):
        return self.__phone

    def getFullName(self):
        return f"{self.__surname} {self.getName()} {self.__secname}"