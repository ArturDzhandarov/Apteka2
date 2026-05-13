# Файл: medicine.py
from general import general


class medicine(general):
    def __init__(self, code=0, name='', group=None, supplier=None,
                 price=0.0, quantity=0, prescription=False):
        general.__init__(self, code, name)
        self.setGroup(group)
        self.setSupplier(supplier)
        self.setPrice(price)
        self.setQuantity(quantity)
        self.setPrescription(prescription)

    def setGroup(self, value):
        self.__group = value

    def setSupplier(self, value):
        self.__supplier = value

    def setPrice(self, value):
        self.__price = value

    def setQuantity(self, value):
        self.__quantity = value

    def setPrescription(self, value):
        self.__prescription = value

    def getGroup(self):
        return self.__group

    def getSupplier(self):
        return self.__supplier

    def getPrice(self):
        return self.__price

    def getQuantity(self):
        return self.__quantity

    def isPrescription(self):
        return self.__prescription