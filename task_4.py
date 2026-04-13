class EmployeeSalary:
    hourly_payment = 400  # переменная класса, почасовой уровень оплаты

    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email): # расчет часов
        hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email): # генерация email
        email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, num):
        cls.hourly_payment = num  # новое значение почасового уровня оплаты

    def salary(self):
        return self.hours * self.hourly_payment


# Тестовые примеры использования
print("=== Пример 1: Обычное создание ===")
emp1 = EmployeeSalary('Ivan', 7, 2, 'i@yandex.ru')
print(f"Часы: {emp1.hours}, Email: {emp1.email}, Зарплата: {emp1.salary()}")

print("\n=== Пример 2: Создание через get_hours ===")
emp2 = EmployeeSalary.get_hours('Ivan', '', 2, 'i@yandex.ru')
print(
    f"Часы расчитаны: {emp2.hours}, Email: {emp2.email}, Зарплата: {emp2.salary()}")

print("\n=== Пример 3: Создание через get_email ===")
emp3 = EmployeeSalary.get_email('Ivan', 7, 2, '')
print(
    f"Часы: {emp3.hours}, Email сгенерирован: {emp3.email}, Зарплата: {emp3.salary()}")

print("\n=== Пример 4: Изменение почасовой оплаты ===")
print(f"Оплата до изменения: {EmployeeSalary.hourly_payment}")
EmployeeSalary.set_hourly_payment(500)
print(f"Оплата после изменения: {EmployeeSalary.hourly_payment}")

print("\n=== Пример 5: Расчет зарплаты ===")
emp4 = EmployeeSalary('Petr', 40, 2, 'petr@mail.ru')
print(f"Зарплата: {emp4.salary()}")  # 40 * 500 = 20000
