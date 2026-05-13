from PyQt5.QtWidgets import QTableWidgetItem
from dbtablewidget import dbTableWidget

class MedicinesTable(dbTableWidget):
    def __init__(self, library, parent=None):
        dbTableWidget.__init__(self, library=library, parent=parent,
                               header=['Название', 'Группа', 'Поставщик',
                                       'Цена', 'На складе', 'Рецепт'])

    def setData(self):
        self.setRowCount(len(self.getLibrary().getMedicineCodes()))
        r = 0
        for m in self.getLibrary().getMedicineList():
            self.setItem(r, 0, QTableWidgetItem(m.getName()))
            self.setItem(r, 1, QTableWidgetItem(m.getGroup().getName() if m.getGroup() else ''))
            self.setItem(r, 2, QTableWidgetItem(m.getSupplier().getName() if m.getSupplier() else ''))
            self.setItem(r, 3, QTableWidgetItem(str(m.getPrice())))
            self.setItem(r, 4, QTableWidgetItem(str(m.getQuantity())))
            self.setItem(r, 5, QTableWidgetItem('Да' if m.isPrescription() else 'Нет'))
            self.appendRowCode(r, m.getCode())
            r += 1