import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'library'))

from PyQt5.QtWidgets import (QApplication, QTabWidget, QVBoxLayout, QWidget,
                              QPushButton, QHBoxLayout, QMainWindow, QAction,
                              QFileDialog, QMessageBox, QSplitter, QLabel,
                              QComboBox, QSpinBox, QTableWidget, QTableWidgetItem,
                              QInputDialog)
from PyQt5.QtCore import Qt
from Pharmacy import Pharmacy
from datasql import datasql
from supplierstable import SuppliersTable
from groupstable import GroupsTable
from medicinestable import MedicinesTable
from customerstable import CustomersTable
from medicineeditform import MedicineEditForm
from datetime import datetime


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Аптека — Информационная система')
        self.resize(900, 600)

        self.__lib = Pharmacy()
        self.__currentFile = 'pharmacy.sqlite'

        if os.path.exists(self.__currentFile):
            self.__loadFromFile(self.__currentFile)

        self.__createMenu()
        self.__tabs = QTabWidget()
        self.setCentralWidget(self.__tabs)

        self.__createSuppliersTab()
        self.__createGroupsTab()
        self.__createMedicinesTab()
        self.__createCustomersTab()
        self.__createSalesTab()
        self.__tabs.currentChanged.connect(self.__onTabChanged)

    def __createMenu(self):
        menubar = self.menuBar()
        fileMenu = menubar.addMenu('Файл')

        openAction = QAction('Открыть...', self)
        openAction.triggered.connect(self.__openFile)
        fileMenu.addAction(openAction)

        saveAction = QAction('Сохранить', self)
        saveAction.triggered.connect(self.__saveFile)
        fileMenu.addAction(saveAction)

        saveAsAction = QAction('Сохранить как...', self)
        saveAsAction.triggered.connect(self.__saveFileAs)
        fileMenu.addAction(saveAsAction)

    # --- Вкладка Поставщики ---
    def __createSuppliersTab(self):
        w = QWidget()
        layout = QVBoxLayout()
        self.__suppliersTable = SuppliersTable(self.__lib)
        layout.addWidget(self.__suppliersTable)

        btnLayout = QHBoxLayout()
        addBtn = QPushButton('Добавить')
        addBtn.clicked.connect(self.__addSupplier)
        delBtn = QPushButton('Удалить')
        delBtn.clicked.connect(self.__delSupplier)
        btnLayout.addWidget(addBtn)
        btnLayout.addWidget(delBtn)
        btnLayout.addStretch()
        layout.addLayout(btnLayout)
        w.setLayout(layout)
        self.__tabs.addTab(w, 'Поставщики')

    # --- Вкладка Группы ---
    def __createGroupsTab(self):
        w = QWidget()
        layout = QVBoxLayout()
        self.__groupsTable = GroupsTable(self.__lib)
        layout.addWidget(self.__groupsTable)

        btnLayout = QHBoxLayout()
        addBtn = QPushButton('Добавить')
        addBtn.clicked.connect(self.__addGroup)
        delBtn = QPushButton('Удалить')
        delBtn.clicked.connect(self.__delGroup)
        btnLayout.addWidget(addBtn)
        btnLayout.addWidget(delBtn)
        btnLayout.addStretch()
        layout.addLayout(btnLayout)
        w.setLayout(layout)
        self.__tabs.addTab(w, 'Группы')

    # --- Вкладка Лекарства (с формой) ---
    def __createMedicinesTab(self):
        w = QWidget()
        layout = QVBoxLayout()

        splitter = QSplitter(Qt.Horizontal)

        # Таблица слева
        self.__medicinesTable = MedicinesTable(self.__lib)
        self.__medicinesTable.currentCellChanged.connect(self.__medicineSelected)
        splitter.addWidget(self.__medicinesTable)

        # Форма справа (изначально скрыта)
        self.__medicineForm = MedicineEditForm(self.__lib)
        self.__medicineForm.hide()
        splitter.addWidget(self.__medicineForm)

        splitter.setSizes([900, 0])
        layout.addWidget(splitter)

        btnLayout = QHBoxLayout()
        addBtn = QPushButton('Добавить')
        addBtn.clicked.connect(self.__addMedicine)
        saveBtn = QPushButton('Сохранить')
        saveBtn.clicked.connect(self.__saveMedicine)
        delBtn = QPushButton('Удалить')
        delBtn.clicked.connect(self.__delMedicine)
        cancelBtn = QPushButton('Отмена')
        cancelBtn.clicked.connect(self.__cancelMedicine)
        btnLayout.addWidget(addBtn)
        btnLayout.addWidget(saveBtn)
        btnLayout.addWidget(delBtn)
        btnLayout.addWidget(cancelBtn)
        btnLayout.addStretch()
        layout.addLayout(btnLayout)

        w.setLayout(layout)
        self.__tabs.addTab(w, 'Лекарства')

    # --- Вкладка Покупатели ---
    def __createCustomersTab(self):
        w = QWidget()
        layout = QVBoxLayout()
        self.__customersTable = CustomersTable(self.__lib)
        layout.addWidget(self.__customersTable)

        btnLayout = QHBoxLayout()
        addBtn = QPushButton('Добавить')
        addBtn.clicked.connect(self.__addCustomer)
        delBtn = QPushButton('Удалить')
        delBtn.clicked.connect(self.__delCustomer)
        btnLayout.addWidget(addBtn)
        btnLayout.addWidget(delBtn)
        btnLayout.addStretch()
        layout.addLayout(btnLayout)
        w.setLayout(layout)
        self.__tabs.addTab(w, 'Покупатели')

    # --- Вкладка Продажи ---
    def     __createSalesTab(self):
        w = QWidget()
        layout = QVBoxLayout()

        # Выбор покупателя
        custLayout = QHBoxLayout()
        custLayout.addWidget(QLabel('Покупатель:'))
        self.__saleCustomerCombo = QComboBox()
        self.__loadCustomerCombo()
        custLayout.addWidget(self.__saleCustomerCombo)
        custLayout.addStretch()
        layout.addLayout(custLayout)

        # Выбор лекарства + количество
        saleLayout = QHBoxLayout()
        saleLayout.addWidget(QLabel('Лекарство:'))
        self.__saleMedicineCombo = QComboBox()
        self.__loadMedicineCombo()
        saleLayout.addWidget(self.__saleMedicineCombo)
        saleLayout.addWidget(QLabel('Кол-во:'))
        self.__saleQuantitySpin = QSpinBox()
        self.__saleQuantitySpin.setRange(1, 999)
        saleLayout.addWidget(self.__saleQuantitySpin)
        addToCartBtn = QPushButton('Добавить в чек')
        addToCartBtn.clicked.connect(self.__addToCart)
        saleLayout.addWidget(addToCartBtn)
        saleLayout.addStretch()
        layout.addLayout(saleLayout)

        # Чек
        self.__cartTable = QTableWidget()
        self.__cartTable.setColumnCount(4)
        self.__cartTable.setHorizontalHeaderLabels(['Лекарство', 'Цена', 'Кол-во', 'Сумма'])
        layout.addWidget(self.__cartTable)

        # Итого
        bottomLayout = QHBoxLayout()
        self.__totalLabel = QLabel('Итого: 0.00 р.')
        bottomLayout.addWidget(self.__totalLabel)
        bottomLayout.addStretch()
        sellBtn = QPushButton('Оформить продажу')
        sellBtn.clicked.connect(self.__makeSale)
        bottomLayout.addWidget(sellBtn)
        layout.addLayout(bottomLayout)

        w.setLayout(layout)
        self.__tabs.addTab(w, 'Продажи')
        self.__cart = []

    # --- Лекарства: показать/скрыть форму ---
    def __medicineSelected(self, row, col):
        code = self.__medicinesTable.getCurrentCode()
        if code:
            self.__medicineForm.setCurrentCode(code)
            self.__medicineForm.show()
            self.__showMedicineForm()

    def __addMedicine(self):
        self.__medicineForm.newClick()
        self.__medicineForm.show()
        self.__showMedicineForm()

    def __saveMedicine(self):
        self.__medicineForm.saveClick()
        self.__medicinesTable.update()
        self.__hideMedicineForm()

    def __delMedicine(self):
        self.__medicineForm.delClick()
        self.__medicinesTable.update()
        self.__hideMedicineForm()

    def __cancelMedicine(self):
        self.__hideMedicineForm()

    def __showMedicineForm(self):
        splitter = self.__medicineForm.parent()
        if splitter:
            splitter.setSizes([500, 400])

    def __hideMedicineForm(self):
        self.__medicineForm.hide()
        splitter = self.__medicineForm.parent()
        if splitter:
            splitter.setSizes([900, 0])

    # --- Поставщики ---
    def __addSupplier(self):
        name, ok = QInputDialog.getText(self, 'Добавить поставщика', 'Название:')
        if ok and name:
            self.__lib.newSupplier(name)
            self.__suppliersTable.update()
            if hasattr(self, '_MainWindow__medicineForm') and self.__medicineForm.isVisible():
                self.__medicineForm.updateCombos()

    def __delSupplier(self):
        code = self.__suppliersTable.getCurrentCode()
        if code:
            self.__lib.removeSupplier(code)
            self.__suppliersTable.update()

    # --- Группы ---
    def __addGroup(self):
        name, ok = QInputDialog.getText(self, 'Добавить группу', 'Название:')
        if ok and name:
            self.__lib.newGroup(name)
            self.__groupsTable.update()
            if hasattr(self, '_MainWindow__medicineForm') and self.__medicineForm.isVisible():
                self.__medicineForm.updateCombos()

    def __delGroup(self):
        code = self.__groupsTable.getCurrentCode()
        if code:
            self.__lib.removeGroup(code)
            self.__groupsTable.update()

    # --- Покупатели ---
    def __addCustomer(self):
        surname, ok = QInputDialog.getText(self, 'Добавить покупателя', 'Фамилия:')
        if ok and surname:
            self.__lib.newCustomer(surname)
            self.__customersTable.update()

    def __delCustomer(self):
        code = self.__customersTable.getCurrentCode()
        if code:
            self.__lib.removeCustomer(code)
            self.__customersTable.update()

    # --- Продажи ---
    def __loadCustomerCombo(self):
        self.__saleCustomerCombo.clear()
        for c in self.__lib.getCustomerList():
            self.__saleCustomerCombo.addItem(c.getFullName(), c.getCode())

    def __loadMedicineCombo(self):
        self.__saleMedicineCombo.clear()
        for m in self.__lib.getMedicineList():
            if m.getQuantity() > 0:
                self.__saleMedicineCombo.addItem(
                    f"{m.getName()} ({m.getQuantity()} шт.) - {m.getPrice()}р.", m.getCode())

    def __addToCart(self):
        code = self.__saleMedicineCombo.currentData()
        if not code:
            return
        med = self.__lib.getMedicine(code)
        qty = self.__saleQuantitySpin.value()
        if qty > med.getQuantity():
            QMessageBox.warning(self, 'Ошибка', 'Недостаточно на складе!')
            return

        self.__cart.append({'medicine': med, 'quantity': qty, 'price': med.getPrice()})
        self.__updateCartTable()
        self.__loadMedicineCombo()

    def __updateCartTable(self):
        self.__cartTable.setRowCount(len(self.__cart))
        total = 0
        for i, item in enumerate(self.__cart):
            med = item['medicine']
            qty = item['quantity']
            price = item['price']
            summ = price * qty
            total += summ
            self.__cartTable.setItem(i, 0, QTableWidgetItem(med.getName()))
            self.__cartTable.setItem(i, 1, QTableWidgetItem(f"{price:.2f}"))
            self.__cartTable.setItem(i, 2, QTableWidgetItem(str(qty)))
            self.__cartTable.setItem(i, 3, QTableWidgetItem(f"{summ:.2f}"))
        self.__totalLabel.setText(f'Итого: {total:.2f} р.')

    def __makeSale(self):
        if not self.__cart:
            QMessageBox.warning(self, 'Ошибка', 'Чек пуст!')
            return

        custCode = self.__saleCustomerCombo.currentData()
        customer = self.__lib.getCustomer(custCode)

        sale = self.__lib.newSale(customer, datetime.now())

        from sale_item import sale_item
        for item in self.__cart:
            med = item['medicine']
            qty = item['quantity']
            price = item['price']

            newCode = 1
            codes = self.__lib.getSaleItemCodes()
            if codes:
                newCode = max(codes) + 1

            si = sale_item(newCode, med, qty, price)
            self.__lib.createSaleItem(si.getCode(), med, qty, price)
            sale.addItem(si)

            med.setQuantity(med.getQuantity() - qty)

        QMessageBox.information(self, 'Готово',
                                f'Продажа оформлена!\nПокупатель: {customer.getFullName()}\n'
                                f'{self.__totalLabel.text()}')

        self.__cart = []
        self.__cartTable.setRowCount(0)
        self.__totalLabel.setText('Итого: 0.00 р.')
        self.__loadMedicineCombo()
        self.__medicinesTable.update()

    # --- Файловые операции ---
    def __loadFromFile(self, filename):
        dsql = datasql(self.__lib, filename, filename)
        dsql.read()
        self.__currentFile = filename

    def __openFile(self):
        filename, _ = QFileDialog.getOpenFileName(self, 'Открыть базу данных',
                                                    os.getcwd(), 'SQLite (*.sqlite)')
        if filename:
            self.__lib.clear()
            self.__loadFromFile(filename)
            self.updateAllTables()
            QMessageBox.information(self, 'Готово', f'Данные загружены из {filename}')

    def __saveFile(self):
        if self.__currentFile:
            dsql = datasql(self.__lib, '', self.__currentFile)
            dsql.write()
            QMessageBox.information(self, 'Готово', f'Данные сохранены в {self.__currentFile}')

    def __saveFileAs(self):
        filename, _ = QFileDialog.getSaveFileName(self, 'Сохранить как...',
                                                    os.getcwd(), 'SQLite (*.sqlite)')
        if filename:
            self.__currentFile = filename
            self.__saveFile()

    def updateAllTables(self):
        if hasattr(self, '_MainWindow__suppliersTable'):
            self.__suppliersTable.update()
        if hasattr(self, '_MainWindow__groupsTable'):
            self.__groupsTable.update()
        if hasattr(self, '_MainWindow__medicinesTable'):
            self.__medicinesTable.update()
        if hasattr(self, '_MainWindow__customersTable'):
            self.__customersTable.update()

    def __onTabChanged(self, index):
        if index == 4:
            self.__loadCustomerCombo()
            self.__loadMedicineCombo()
        # Обновляем таблицу лекарств при возврате на вкладку "Лекарства"
        if index == 2:
            self.__medicinesTable.update()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())