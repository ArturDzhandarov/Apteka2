from PyQt5.QtWidgets import QTableWidgetItem
from dbtablewidget import dbTableWidget

class CustomersTable(dbTableWidget):
    def __init__(self, library, parent=None):
        dbTableWidget.__init__(self, library=library, parent=parent,
                               header=['Фамилия', 'Имя', 'Отчество', 'Телефон'])

    def setData(self):
        self.setRowCount(len(self.getLibrary().getCustomerCodes()))
        r = 0
        for c in self.getLibrary().getCustomerList():
            self.setItem(r, 0, QTableWidgetItem(c.getSurname()))
            self.setItem(r, 1, QTableWidgetItem(c.getName()))
            self.setItem(r, 2, QTableWidgetItem(c.getSecname()))
            self.setItem(r, 3, QTableWidgetItem(c.getPhone()))
            self.appendRowCode(r, c.getCode())
            r += 1