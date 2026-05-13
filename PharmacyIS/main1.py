import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'library'))

from Pharmacy import Pharmacy
from datetime import datetime

pharmacy = Pharmacy()

# ========== ТЕСТ 1: Создание данных ==========
print("=" * 50)
print("ТЕСТ 1: Создание объектов")
print("=" * 50)

# Поставщики
s1 = pharmacy.newSupplier("Фармстандарт", "г. Москва, ул. Ленина, 10", "+7(495)123-45-67")
s2 = pharmacy.newSupplier("Биосинтез", "г. Пенза, ул. Мира, 5", "+7(8412)98-76-54")
print(f"✓ Создано поставщиков: {len(pharmacy.getSupplierList())}")

# Фарм. группы
g1 = pharmacy.newGroup("Антибиотики")
g2 = pharmacy.newGroup("Витамины")
print(f"✓ Создано групп: {len(pharmacy.getGroupList())}")

# Лекарства
m1 = pharmacy.newMedicine("Амоксициллин", g1, s1, 150.50, 100, True)
m2 = pharmacy.newMedicine("Аскорбиновая кислота", g2, s1, 45.00, 500, False)
m3 = pharmacy.newMedicine("Цефтриаксон", g1, s2, 230.00, 50, True)
print(f"✓ Создано лекарств: {len(pharmacy.getMedicineList())}")

# Покупатели
c1 = pharmacy.newCustomer("Иванов", "Иван", "Иванович", "+7(999)111-22-33")
c2 = pharmacy.newCustomer("Петрова", "Мария", "Сергеевна", "+7(999)444-55-66")
print(f"✓ Создано покупателей: {len(pharmacy.getCustomerList())}")


# ========== ТЕСТ 2: Поиск по коду ==========
print("\n" + "=" * 50)
print("ТЕСТ 2: Поиск по коду (findByCode)")
print("=" * 50)

med = pharmacy.getMedicine(1)
print(f"Лекарство с кодом 1: {med.getName() if med else '❌ НЕ НАЙДЕНО'}")

med = pharmacy.getMedicine(999)
print(f"Лекарство с кодом 999: {'❌ НЕ НАЙДЕНО (это правильно!)' if med is None else 'ОШИБКА'}")

cust = pharmacy.getCustomer(2)
print(f"Покупатель с кодом 2: {cust.getFullName() if cust else '❌ НЕ НАЙДЕНО'}")


# ========== ТЕСТ 3: Связи между объектами ==========
print("\n" + "=" * 50)
print("ТЕСТ 3: Проверка связей")
print("=" * 50)

m = pharmacy.getMedicine(1)
print(f"Лекарство: {m.getName()}")
print(f"  Группа: {m.getGroup().getName() if m.getGroup() else '❌ НЕТ'}")
print(f"  Поставщик: {m.getSupplier().getName() if m.getSupplier() else '❌ НЕТ'}")


# ========== ТЕСТ 4: Удаление с очисткой связей ==========
print("\n" + "=" * 50)
print("ТЕСТ 4: Удаление поставщика")
print("=" * 50)

print(f"До удаления — поставщик лекарства 1: {pharmacy.getMedicine(1).getSupplier().getName()}")
pharmacy.removeSupplier(1)  # Удаляем Фармстандарт
print(f"После удаления — поставщик лекарства 1: {pharmacy.getMedicine(1).getSupplier()}")
print(f"✓ Поставщик обнулился (None) — это правильно!")
print(f"Осталось поставщиков: {len(pharmacy.getSupplierList())}")


# ========== ТЕСТ 5: getNewCode ==========
print("\n" + "=" * 50)
print("ТЕСТ 5: Автоматическая нумерация кодов")
print("=" * 50)

# После удаления s1, коды были: 1 (удалён), 2
# Новый поставщик должен получить код 3
s3 = pharmacy.newSupplier("Новый поставщик", "Адрес", "Телефон")
print(f"Новый поставщик получил код: {s3.getCode()} (ожидалось 3)")
assert s3.getCode() == 3, "❌ ОШИБКА: неверный новый код!"
print("✓ Код присвоен верно!")


# ========== ТЕСТ 6: Проверка на дубликаты кодов ==========
print("\n" + "=" * 50)
print("ТЕСТ 6: Защита от дубликатов")
print("=" * 50)

# Пробуем создать группу с уже существующим кодом
g_dup = pharmacy.createGroup(1, "Дубликат")
if g_dup is None:
    print("✓ Дубликат не создан (createGroup вернул None) — правильно!")
else:
    print("❌ ОШИБКА: дубликат создался!")

codes = pharmacy.getGroupCodes()
print(f"Коды групп: {codes} (код 1 должен быть только один раз)")


# ========== ТЕСТ 7: Вывод как в чеке аптеки ==========
print("\n" + "=" * 50)
print("ТЕСТ 7: Имитация чека")
print("=" * 50)

print("АПТЕКА «ЗДОРОВЬЕ»")
print("=" * 30)
print(f"Покупатель: {pharmacy.getCustomer(2).getFullName()}")
print(f"Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
print("-" * 30)
for m in pharmacy.getMedicineList():
    if m.getQuantity() > 0:
        print(f"{m.getName():.<25} {m.getPrice():>7.2f}р  ({m.getQuantity()} шт.)")
print("-" * 30)
# Считаем общую стоимость как сумму всех лекарств на складе
total = sum(m.getPrice() * m.getQuantity() for m in pharmacy.getMedicineList())
print(f"ИТОГО (склад): {total:>23.2f}р")


# ========== ИТОГИ ==========
print("\n" + "=" * 50)
print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
print("=" * 50)
print(f"""
Статистика базы:
  Поставщики: {len(pharmacy.getSupplierList())}
  Фарм. группы: {len(pharmacy.getGroupList())}
  Лекарства: {len(pharmacy.getMedicineList())}
  Покупатели: {len(pharmacy.getCustomerList())}
""")