from PyQt5.QtWidgets import (QWidget, QGridLayout, QVBoxLayout, QHBoxLayout,
                              QLineEdit, QPushButton, QLabel, QComboBox,
                              QDoubleSpinBox, QSpinBox, QCheckBox)
from libwidget import libWidget


class MedicineEditForm(QWidget, libWidget):
    def __init__(self, library=None, parent=None):
        QWidget.__init__(self, parent=parent)
        libWidget.__init__(self, library)

        self.__currentCode = 0

        # Поля ввода
        self.__nameEdit = QLineEdit()
        self.__groupCombo = QComboBox()
        self.__supplierCombo = QComboBox()
        self.__priceSpin = QDoubleSpinBox()
        self.__priceSpin.setRange(0, 999999.99)
        self.__priceSpin.setDecimals(2)
        self.__quantitySpin = QSpinBox()
        self.__quantitySpin.setRange(0, 999999)
        self.__prescriptionCheck = QCheckBox('Рецептурное')

        # Сетка
        grid = QGridLayout()
        grid.addWidget(QLabel('Название:'), 0, 0)
        grid.addWidget(self.__nameEdit, 0, 1)
        grid.addWidget(QLabel('Группа:'), 1, 0)
        grid.addWidget(self.__groupCombo, 1, 1)
        grid.addWidget(QLabel('Поставщик:'), 2, 0)
        grid.addWidget(self.__supplierCombo, 2, 1)
        grid.addWidget(QLabel('Цена:'), 3, 0)
        grid.addWidget(self.__priceSpin, 3, 1)
        grid.addWidget(QLabel('Количество:'), 4, 0)
        grid.addWidget(self.__quantitySpin, 4, 1)
        grid.addWidget(self.__prescriptionCheck, 5, 1)

        # Без кнопок — они снаружи
        vbox = QVBoxLayout()
        vbox.addLayout(grid)
        vbox.addStretch()

        self.setLayout(vbox)

    def setCurrentCode(self, code):
        self.__currentCode = code
        self.__updateForm()
        self.__loadCombos()

    def getCurrentCode(self):
        return self.__currentCode

    def __loadCombos(self):
        self.__groupCombo.clear()
        currentGroupCode = None
        if self.__currentCode and self.__currentCode in self.getLibrary().getMedicineCodes():
            med = self.getLibrary().getMedicine(self.__currentCode)
            if med.getGroup():
                currentGroupCode = med.getGroup().getCode()

        for g in self.getLibrary().getGroupList():
            self.__groupCombo.addItem(g.getName(), g.getCode())
            if g.getCode() == currentGroupCode:
                self.__groupCombo.setCurrentIndex(self.__groupCombo.count() - 1)

        self.__supplierCombo.clear()
        currentSupplierCode = None
        if self.__currentCode and self.__currentCode in self.getLibrary().getMedicineCodes():
            med = self.getLibrary().getMedicine(self.__currentCode)
            if med.getSupplier():
                currentSupplierCode = med.getSupplier().getCode()

        for s in self.getLibrary().getSupplierList():
            self.__supplierCombo.addItem(s.getName(), s.getCode())
            if s.getCode() == currentSupplierCode:
                self.__supplierCombo.setCurrentIndex(self.__supplierCombo.count() - 1)

    def updateCombos(self):
        # Запоминаем текущий выбранный код
        currentGroup = self.__groupCombo.currentData()
        currentSupplier = self.__supplierCombo.currentData()

        self.__loadCombos()

        # Восстанавливаем выбор, если он был
        if currentGroup:
            idx = self.__groupCombo.findData(currentGroup)
            if idx >= 0:
                self.__groupCombo.setCurrentIndex(idx)
        if currentSupplier:
            idx = self.__supplierCombo.findData(currentSupplier)
            if idx >= 0:
                self.__supplierCombo.setCurrentIndex(idx)

    def __updateForm(self):
        if self.__currentCode and self.__currentCode in self.getLibrary().getMedicineCodes():
            med = self.getLibrary().getMedicine(self.__currentCode)
            self.__nameEdit.setText(med.getName())
            self.__priceSpin.setValue(med.getPrice())
            self.__quantitySpin.setValue(med.getQuantity())
            self.__prescriptionCheck.setChecked(med.isPrescription())
        else:
            self.__nameEdit.clear()
            self.__priceSpin.setValue(0)
            self.__quantitySpin.setValue(0)
            self.__prescriptionCheck.setChecked(False)

    def newClick(self):
        self.__currentCode = 0
        self.__nameEdit.clear()
        self.__priceSpin.setValue(0)
        self.__quantitySpin.setValue(0)
        self.__prescriptionCheck.setChecked(False)
        self.__loadCombos()

    def saveClick(self):
        name = self.__nameEdit.text().strip()
        if not name:
            return

        group_code = self.__groupCombo.currentData()
        supplier_code = self.__supplierCombo.currentData()
        group = self.getLibrary().getGroup(group_code) if group_code else None
        supplier = self.getLibrary().getSupplier(supplier_code) if supplier_code else None
        price = self.__priceSpin.value()
        quantity = self.__quantitySpin.value()
        prescription = self.__prescriptionCheck.isChecked()

        if self.__currentCode and self.__currentCode in self.getLibrary().getMedicineCodes():
            med = self.getLibrary().getMedicine(self.__currentCode)
            med.setName(name)
            med.setGroup(group)
            med.setSupplier(supplier)
            med.setPrice(price)
            med.setQuantity(quantity)
            med.setPrescription(prescription)
        else:
            med = self.getLibrary().newMedicine(name, group, supplier, price, quantity, prescription)
            self.__currentCode = med.getCode()

    def delClick(self):
        if self.__currentCode and self.__currentCode in self.getLibrary().getMedicineCodes():
            self.getLibrary().removeMedicine(self.__currentCode)
            self.__currentCode = 0
            self.__updateForm()
            self.__loadCombos()