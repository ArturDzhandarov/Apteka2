# Файл: library/supplierstable.py
from PyQt5.QtWidgets import QTableWidgetItem
from dbtablewidget import dbTableWidget

class SuppliersTable(dbTableWidget):
    def __init__(self, library, parent=None):
        dbTableWidget.__init__(self, library=library, parent=parent,
                               header=['Название', 'Адрес', 'Телефон'])

    def setData(self):
        self.setRowCount(len(self.getLibrary().getSupplierCodes()))
        r = 0
        for s in self.getLibrary().getSupplierList():
            self.setItem(r, 0, QTableWidgetItem(s.getName()))
            self.setItem(r, 1, QTableWidgetItem(s.getAddress()))
            self.setItem(r, 2, QTableWidgetItem(s.getPhone()))
            self.appendRowCode(r, s.getCode())
            r += 1