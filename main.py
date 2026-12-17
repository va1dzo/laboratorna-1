
print("Hello, World!")

# Створення змінних
a = 10
b = 5.5
c = 2 + 3j
name = "Vadym"
is_student = True
my_list = [1, 2, 3]
my_tuple = (1, 2, 3)
my_set = {1, 2, 3}
my_dict = {"age": 16}
nothing = None

# Виведення значень та типів
print("Значення та типи змінних:")

variables = [a, b, c, name, is_student,
             my_list, my_tuple, my_set, my_dict, nothing]

for variable in variables:
    print(variable, type(variable))

# Арифметичні оператори
print("Додавання:", a + b)
print("Віднімання:", a - b)
print("Множення:", a * b)
print("Ділення:", a / b)
print("Остача:", a % b)
print("Степінь:", a ** 2)

# Оператори порівняння
print(a == b)
print(a != b)
print(a > b)
print(a < b)

# Логічні оператори
print(True and False)
print(True or False)
print(not True)

# Оператори присвоєння
x = 10
x += 5
x -= 2
x *= 2
print("Результат:", x)

# Оператори належності
print(2 in my_list)
print(5 not in my_list)

# Побітові оператори
print(5 & 3)
print(5 | 3)
print(5 ^ 3)
print(5 << 1)
print(5 >> 1)
