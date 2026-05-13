# Файл: Pharmacy.py
from SupplierList import SupplierList
from MedicineGroupList import MedicineGroupList
from MedicineList import MedicineList
from CustomerList import CustomerList
from SaleList import SaleList
from SaleItemList import SaleItemList


class Pharmacy:
    def __init__(self):
        self.__supplierList = SupplierList()
        self.__groupList = MedicineGroupList()
        self.__medicineList = MedicineList()
        self.__customerList = CustomerList()
        self.__saleList = SaleList()
        self.__saleItemList = SaleItemList()

    def clear(self):
        self.__supplierList.clear()
        self.__groupList.clear()
        self.__medicineList.clear()
        self.__customerList.clear()
        self.__saleList.clear()
        self.__saleItemList.clear()

    # --- Поставщики ---
    def getSupplier(self, code):
        return self.__supplierList.findByCode(code)

    def getSupplierList(self):
        return self.__supplierList.getItems()

    def getSupplierCodes(self):
        return self.__supplierList.getCodes()

    def createSupplier(self, code, name='', address='', phone=''):
        return self.__supplierList.createItem(code, name, address, phone)

    def newSupplier(self, name='', address='', phone=''):
        return self.__supplierList.newItem(name, address, phone)

    def removeSupplier(self, code):
        self.__supplierList.removeItem(code)
        for med in self.__medicineList.getItems():
            if med.getSupplier() and med.getSupplier().getCode() == code:
                med.setSupplier(None)

    # --- Фарм. группы ---
    def getGroup(self, code):
        return self.__groupList.findByCode(code)

    def getGroupList(self):
        return self.__groupList.getItems()

    def getGroupCodes(self):
        return self.__groupList.getCodes()

    def createGroup(self, code, name=''):
        return self.__groupList.createItem(code, name)

    def newGroup(self, name=''):
        return self.__groupList.newItem(name)

    def removeGroup(self, code):
        self.__groupList.removeItem(code)
        for med in self.__medicineList.getItems():
            if med.getGroup() and med.getGroup().getCode() == code:
                med.setGroup(None)

    # --- Лекарства ---
    def getMedicine(self, code):
        return self.__medicineList.findByCode(code)

    def getMedicineList(self):
        return self.__medicineList.getItems()

    def getMedicineCodes(self):
        return self.__medicineList.getCodes()

    def createMedicine(self, code, name='', group=None, supplier=None,
                       price=0.0, quantity=0, prescription=False):
        return self.__medicineList.createItem(code, name, group, supplier, price, quantity, prescription)

    def newMedicine(self, name='', group=None, supplier=None,
                    price=0.0, quantity=0, prescription=False):
        return self.__medicineList.newItem(name, group, supplier, price, quantity, prescription)

    def removeMedicine(self, code):
        self.__medicineList.removeItem(code)

    # --- Покупатели ---
    def getCustomer(self, code):
        return self.__customerList.findByCode(code)

    def getCustomerList(self):
        return self.__customerList.getItems()

    def getCustomerCodes(self):
        return self.__customerList.getCodes()

    def createCustomer(self, code, surname='', name='', secname='', phone=''):
        return self.__customerList.createItem(code, surname, name, secname, phone)

    def newCustomer(self, surname='', name='', secname='', phone=''):
        return self.__customerList.newItem(surname, name, secname, phone)

    def removeCustomer(self, code):
        self.__customerList.removeItem(code)

    # --- Продажи ---
    def getSale(self, code):
        return self.__saleList.findByCode(code)

    def getSaleList(self):
        return self.__saleList.getItems()

    def getSaleCodes(self):
        return self.__saleList.getCodes()

    def createSale(self, code, customer=None, date=None):
        return self.__saleList.createItem(code, customer, date)

    def newSale(self, customer=None, date=None):
        return self.__saleList.newItem(customer, date)

    def removeSale(self, code):
        self.__saleList.removeItem(code)

    # --- Позиции продаж ---
    def getSaleItem(self, code):
        return self.__saleItemList.findByCode(code)

    def getSaleItemList(self):
        return self.__saleItemList.getItems()

    def getSaleItemCodes(self):
        return self.__saleItemList.getCodes()

    def createSaleItem(self, code, medicine=None, quantity=1, price=0.0):
        return self.__saleItemList.createItem(code, medicine, quantity, price)

    def newSaleItem(self, medicine=None, quantity=1, price=0.0):
        return self.__saleItemList.newItem(medicine, quantity, price)