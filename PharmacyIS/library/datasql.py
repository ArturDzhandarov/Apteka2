# Файл: library/datasql.py
import os
import sqlite3 as db
from data import data


class datasql(data):
    def read(self):
        conn = db.connect(self.getInp())
        curs = conn.cursor()

        # Читаем поставщиков
        curs.execute('SELECT code, name, address, phone FROM supplier')
        for r in curs.fetchall():
            self.getLib().createSupplier(r[0], r[1], r[2], r[3])

        # Читаем фарм. группы
        curs.execute('SELECT code, name FROM medicine_group')
        for r in curs.fetchall():
            self.getLib().createGroup(r[0], r[1])

        # Читаем лекарства
        curs.execute('SELECT code, name, group_code, supplier_code, price, quantity, prescription FROM medicine')
        for r in curs.fetchall():
            group = self.getLib().getGroup(r[2]) if r[2] else None
            supplier = self.getLib().getSupplier(r[3]) if r[3] else None
            self.getLib().createMedicine(r[0], r[1], group, supplier, r[4], r[5], bool(r[6]))

        # Читаем покупателей
        curs.execute('SELECT code, surname, name, secname, phone FROM customer')
        for r in curs.fetchall():
            self.getLib().createCustomer(r[0], r[1], r[2], r[3], r[4])

        # Читаем продажи
        curs.execute('SELECT code, customer_code, sale_date FROM sale')
        for r in curs.fetchall():
            customer = self.getLib().getCustomer(r[1]) if r[1] else None
            self.getLib().createSale(r[0], customer, r[2])

        # Читаем позиции продаж
        curs.execute('SELECT code, sale_code, medicine_code, quantity, price FROM sale_item')
        for r in curs.fetchall():
            medicine = self.getLib().getMedicine(r[2]) if r[2] else None
            item = self.getLib().createSaleItem(r[0], medicine, r[3], r[4])
            sale = self.getLib().getSale(r[1])
            if sale and item:
                sale.addItem(item)

        conn.close()

    def write(self):
        # Удаляем старый файл, если есть
        if os.path.exists(self.getOut()):
            os.remove(self.getOut())

        conn = db.connect(self.getOut())
        curs = conn.cursor()

        # Создаём таблицы
        curs.executescript("""
            PRAGMA foreign_keys = ON;

            CREATE TABLE supplier (
                code INTEGER PRIMARY KEY,
                name TEXT,
                address TEXT,
                phone TEXT
            );

            CREATE TABLE medicine_group (
                code INTEGER PRIMARY KEY,
                name TEXT
            );

            CREATE TABLE medicine (
                code INTEGER PRIMARY KEY,
                name TEXT,
                group_code INTEGER REFERENCES medicine_group(code) ON UPDATE CASCADE ON DELETE SET NULL,
                supplier_code INTEGER REFERENCES supplier(code) ON UPDATE CASCADE ON DELETE SET NULL,
                price REAL,
                quantity INTEGER,
                prescription INTEGER
            );

            CREATE TABLE customer (
                code INTEGER PRIMARY KEY,
                surname TEXT,
                name TEXT,
                secname TEXT,
                phone TEXT
            );

            CREATE TABLE sale (
                code INTEGER PRIMARY KEY,
                customer_code INTEGER REFERENCES customer(code) ON UPDATE CASCADE ON DELETE SET NULL,
                sale_date TEXT
            );

            CREATE TABLE sale_item (
                code INTEGER PRIMARY KEY,
                sale_code INTEGER REFERENCES sale(code) ON UPDATE CASCADE ON DELETE CASCADE,
                medicine_code INTEGER REFERENCES medicine(code) ON UPDATE CASCADE ON DELETE SET NULL,
                quantity INTEGER,
                price REAL
            );
        """)

        # Заполняем данными
        for s in self.getLib().getSupplierList():
            curs.execute("INSERT INTO supplier(code, name, address, phone) VALUES(?, ?, ?, ?)",
                         (s.getCode(), s.getName(), s.getAddress(), s.getPhone()))

        for g in self.getLib().getGroupList():
            curs.execute("INSERT INTO medicine_group(code, name) VALUES(?, ?)",
                         (g.getCode(), g.getName()))

        for m in self.getLib().getMedicineList():
            group_code = m.getGroup().getCode() if m.getGroup() else None
            supplier_code = m.getSupplier().getCode() if m.getSupplier() else None
            curs.execute(
                "INSERT INTO medicine(code, name, group_code, supplier_code, price, quantity, prescription) VALUES(?, ?, ?, ?, ?, ?, ?)",
                (m.getCode(), m.getName(), group_code, supplier_code, m.getPrice(), m.getQuantity(),
                 int(m.isPrescription())))

        for c in self.getLib().getCustomerList():
            curs.execute("INSERT INTO customer(code, surname, name, secname, phone) VALUES(?, ?, ?, ?, ?)",
                         (c.getCode(), c.getSurname(), c.getName(), c.getSecname(), c.getPhone()))

        for s in self.getLib().getSaleList():
            customer_code = s.getCustomer().getCode() if s.getCustomer() else None
            curs.execute("INSERT INTO sale(code, customer_code, sale_date) VALUES(?, ?, ?)",
                         (s.getCode(), customer_code, str(s.getDate())))

        for item in self.getLib().getSaleItemList():
            medicine_code = item.getMedicine().getCode() if item.getMedicine() else None
            curs.execute("INSERT INTO sale_item(code, sale_code, medicine_code, quantity, price) VALUES(?, ?, ?, ?, ?)",
                         (item.getCode(), None, medicine_code, item.getQuantity(), item.getPrice()))

        conn.commit()
        conn.close()