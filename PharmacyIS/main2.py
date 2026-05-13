import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'library'))

from Pharmacy import Pharmacy
from datasql import datasql

print("=" * 50)
print("ТЕСТ: СОХРАНЕНИЕ В SQLite")
print("=" * 50)

# Удаляем старый файл, если есть
db_file = 'pharmacy.sqlite'
if os.path.exists(db_file):
    os.remove(db_file)
    print("Старый файл БД удалён")

# 1. Создаём данные в памяти
lib1 = Pharmacy()
s1 = lib1.newSupplier("Фармстандарт", "Москва", "+74951234567")
g1 = lib1.newGroup("Антибиотики")
m1 = lib1.newMedicine("Амоксициллин", g1, s1, 150.50, 100, True)
c1 = lib1.newCustomer("Иванов", "Иван", "Иванович", "+79991112233")

print(f"Создано: {len(lib1.getSupplierList())} поставщиков, "
      f"{len(lib1.getGroupList())} групп, "
      f"{len(lib1.getMedicineList())} лекарств, "
      f"{len(lib1.getCustomerList())} покупателей")

# 2. Сохраняем в файл
dsql = datasql(lib1, '', db_file)
dsql.write()
print("\n✓ Данные сохранены в pharmacy.sqlite")

# 3. Загружаем в новый объект
lib2 = Pharmacy()
dsql2 = datasql(lib2, db_file, '')
dsql2.read()
print("✓ Данные загружены из pharmacy.sqlite в новый объект")

# 4. Сравнение
print("\n" + "=" * 50)
print("СРАВНЕНИЕ ДО И ПОСЛЕ:")
print("=" * 50)

print("\nПоставщики:")
for s in lib2.getSupplierList():
    print(f"  [{s.getCode()}] {s.getName()}, {s.getAddress()}, {s.getPhone()}")

print("\nФарм. группы:")
for g in lib2.getGroupList():
    print(f"  [{g.getCode()}] {g.getName()}")

print("\nЛекарства:")
for m in lib2.getMedicineList():
    group_name = m.getGroup().getName() if m.getGroup() else "—"
    supplier_name = m.getSupplier().getName() if m.getSupplier() else "—"
    presc = "рецепт" if m.isPrescription() else "без рецепта"
    print(f"  [{m.getCode()}] {m.getName()} | группа: {group_name} | "
          f"поставщик: {supplier_name} | цена: {m.getPrice()}р | "
          f"на складе: {m.getQuantity()} | {presc}")

print("\nПокупатели:")
for c in lib2.getCustomerList():
    print(f"  [{c.getCode()}] {c.getFullName()}, тел: {c.getPhone()}")

print(f"\n✓ Итог: {len(lib1.getSupplierList())} == {len(lib2.getSupplierList())} поставщиков")
print(f"✓ Итог: {len(lib1.getMedicineList())} == {len(lib2.getMedicineList())} лекарств")
print(f"✓ Итог: {len(lib1.getCustomerList())} == {len(lib2.getCustomerList())} покупателей")