# Специальные (магические) методы класса

"""
В Python существуют специальные методы,
также известные как магические методы или дандер-методы
(потому что их имена начинаются и заканчиваются двойным подчёркиванием,
от "double under").
Эти методы позволяют объектам определённых классов
взаимодействовать с базовыми конструкциями языка,
такими как оператор сложения +, функция len(), приведение к строке и другие.
Они предоставляют способ для переопределения
или расширения поведения объектов по умолчанию.


"""



'''
Магические методы класса - это специальные методы, 
которые начинаются и заканчиваются
двойными подчеркниваниями.

Что они делают?

Магические методы позволяют настраивать функциональность 
ваших классов для интеграции
с встроенными возможностями языка. 
Эти методы позволяют классам вести себя как встроенные типы данных.

C помощью специальных методов можно написать инструкции для объектов класса,
т.е. например можно научить объекты классов взаимодействовать +, *, /, -.

Специальные методы записываются внутри класса,
они всегда записываются двумя нижними подчеркиваниями.

'''

#Конструктор __init__:
'''
Инициализация объектов при создании
Что такое конструктор?

Конструктор в Python — это метод __init__, 
который вызывается автоматически при создании 
нового экземпляра класса. Он используется для инициализации атрибутов объекта.
Синтаксис метода __init__

class MyClass:
    def __init__(self, параметры):
        # Инициализация атрибутов объекта

Пример использования конструктора
'''
#Пример 1: Класс Person
"""
class Person:
    def __init__(self, name, age):
        self.name = name  # Атрибут экземпляра
        self.age = age    # Атрибут экземпляра
        print("БАРСУК")

    def greet(self):
        print(f"Привет! Меня зовут {self.name}, мне {self.age} лет.")

# Создание объекта
person1 = Person("Алиса", 25)
person1.greet()  # Вывод: Привет! Меня зовут Алиса, мне 25 лет.
person2 = Person("Джим", 45)
person2.greet()
"""

'''
В этом примере при создании объекта person1 вызывается конструктор __init__, 
который устанавливает значения атрибутов name и age.
Примечания:

Параметр self всегда должен быть первым параметром методов класса. Он ссылается на текущий экземпляр класса.
Конструктор может иметь любое количество дополнительных параметров для инициализации объекта.

Зачем нужен конструктор?

    Инициализация атрибутов: Позволяет установить начальное состояние объекта.
    Проверка данных: Можно добавить валидацию входных параметров.
    Упрощение создания объектов:
    Позволяет создавать объекты с заданными параметрами 
    без необходимости устанавливать атрибуты вручную после создания.


'''
####

'''
Что такое магические методы?

Магические методы — это специальные методы, которые предоставляют объекты, 
чтобы интегрироваться с встроенными функциями и операторами Python. 
Они позволяют объектам вести себя как встроенные типы данных.
 
 
Методы __str__ и __repr__: Строковое представление объектов
Метод __repr__

    Предназначен для отображения в интерактивной оболочке и отладки.
    Должен возвращать строку, которая однозначно идентифицирует объект. 
    Обычно это строка, которую можно использовать для воссоздания объекта.

Синтаксис:

def __repr__(self):
    return "SomeString"

Метод __str__

    Предназначен для отображения объекта при вызове функций print() и str().
    Должен возвращать информативное, понятное пользователю строковое представление объекта.

Синтаксис:

def __str__(self):
    return "SomeString"
'''
#Пример 2:
"""
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person('{self.name}', {self.age})"

    def __str__(self):
        return f"{self.name}, {self.age} лет"

person1 = Person("Боб", 25)
print(person1)          # Вывод: Боб, 25 лет
print(repr(person1))    # Вывод: Person('Боб', 25)
"""
'''
    print(person1) вызывает __str__.
    print(repr(person1)) или просто person1 в интерактивной оболочке вызывает __repr__.

Когда использовать __repr__ и __str__?

    __repr__ должен возвращать официальный, точный способ воссоздания объекта. 
    Если это невозможно, то стоит включить максимально информативную информацию об объекте.
    __str__ должен возвращать читабельное, удобное для пользователя отображение объекта.
'''
#Метод __len__
"""
    Позволяет определить поведение функции len() для объектов вашего класса.
    Должен возвращать целое число, представляющее количество элементов или размер объекта.
"""
#Пример 3:
"""
class MyCollection:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

collection = MyCollection([155, 32, 233, 325, 1])
print(len(collection))  # Вывод: 4
"""
'''
Метод __del__: Деструктор

    Вызывается при удалении объекта, когда счётчик ссылок на него становится нулевым.
    Внимание: Использовать деструкторы в Python нужно с осторожностью, 
    так как сборщик мусора сам управляет жизненным циклом объектов.

Пример:

class MyClass:
    def __del__(self):
        print("Объект удалён")

obj = MyClass()
del obj  # Вывод: Объект удалён


Метод __getitem__

Позволяет объектам вашего класса поддерживать операции 
индексирования и срезов, как у списков и кортежей.
'''
#Пример 4:
"""
class MyList:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        return self.data[index]

my_list = MyList([10, 20, 30, 40])
print(my_list[2])       # Вывод: 30
print(my_list[1:3])     # Вывод: [20, 30]
"""
'''
2.5. Другие магические методы
Метод __setitem__

    Позволяет устанавливать значения по индексу.
'''
#Пример 5:
"""
class MyList:
    def __init__(self, data):
        self.data = data

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        self.data[index] = value

my_list = MyList([1, 2, 3])
my_list[1] = 20
print(my_list[1])  # Вывод: 20
"""
'''
Методы арифметических операций

    __add__(self, other): определяет поведение для операции сложения +.
    __sub__(self, other): вычитание -.
    __mul__(self, other): умножение *.
    И так далее для других арифметических операций.

Пример:

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(1, 2)
v2 = Vector(3, 4)
v3 = v1 + v2
print(v3)  # Вывод: Vector(4, 6)

Методы сравнения

    __eq__(self, other): определяет поведение для проверки на равенство ==.
    __lt__(self, other): меньше <.
    __le__(self, other): меньше или равно <=.
    И так далее для других операций сравнения.
'''
#Пример6:
"""
class Word:
    def __init__(self, text):
        self.text = text

    def __eq__(self, other):
        return self.text.lower() == other.text.lower()

w1 = Word("Hello")
w2 = Word("hello")
print(w1 == w2)  # Вывод: True
wo1 = "Hello"
wo2 = "hello"
print(wo1 == wo2)

"""

#
'''
3. Практические примеры использования магических методов
3.1. Класс BankAccount с магическими методами

Создадим класс банковского счета, который поддерживает сложение и сравнение счетов.
'''
"""
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def __str__(self):
        return f"Счёт {self.owner}: {self.balance} руб."

    def __add__(self, other):
        return BankAccount(self.owner + " & " + other.owner, self.balance + other.balance)

    def __eq__(self, other):
        return self.balance == other.balance

account1 = BankAccount("Алиса", 5000)
account2 = BankAccount("Боб", 7000)

print(account1)           # Вывод: Счёт Алиса: 5000 руб.
print(account2)           # Вывод: Счёт Боб: 7000 руб.

joint_account = account1 + account2
print(joint_account)      # Вывод: Счёт Алиса & Боб: 12000 руб.

print(account1 == account2)  # Вывод: False
"""

#3.2. Класс Polynomial для работы с уравнениями
"""
class Polynomial:
    def __init__(self, coefficients):
        # coefficients: список коэффициентов, начиная с коэффициента при x^0
        self.coefficients = coefficients

    def __str__(self):
        terms = []
        for power, coeff in enumerate(self.coefficients):
            if coeff:
                terms.append(f"{coeff}x^{power}")
        return " + ".join(terms)

    def __add__(self, other):
        # Сложение двух многочленов
        max_len = max(len(self.coefficients), len(other.coefficients))
        coeffs = []
        for i in range(max_len):
            coeff1 = self.coefficients[i] if i < len(self.coefficients) else 0
            coeff2 = other.coefficients[i] if i < len(other.coefficients) else 0
            coeffs.append(coeff1 + coeff2)
        return Polynomial(coeffs)





p1 = Polynomial([1, 2, 3])     # 1 + 2x^1 + 3x^2
p2 = Polynomial([3, 4])        # 3 + 4x^1

print("p1 =", p1)              # Вывод: p1 = 1x^0 + 2x^1 + 3x^2
print("p2 =", p2)              # Вывод: p2 = 3x^0 + 4x^1

p3 = p1 + p2
print("p1 + p2 =", p3)         # Вывод: p1 + p2 = 4x^0 + 6x^1 + 3x^2
"""



# pr1 Пример взаимодействия объектов
"""
print(1 + 2) # 1 и 2 тут объекты int
print('1' + '2') # 1 и 2 тут объекты str
print(1 + '2') #error unsupported operand type(s) for +
"""

# pr2 Взаимодействие объектов класса с помощью + и -

"""
class Chislo:
    def __init__(self, n):
        self.atN = n # атрибут объекта

    def __add__(self, other):  # НАУЧИЛИ ОБЪЕКТЫ КЛАССА ВЗАИМОДЕЙСТВОВАТЬ С ДРУГ ДРУГОМ В ОПЕРАЦИИ +
        # other - является объектов класса Chislo
        return self.atN + other.atN

    def __sub__(self, other):  # НАУЧИЛИ ОБЪЕКТЫ КЛАССА ВЗАИМОДЕЙСТВОВАТЬ С ДРУГ ДРУГОМ В ОПЕРАЦИИ -
        return self.atN - other.atN

    def __mul__(self, other):
        return self.atN * other.atN


odin = Chislo(1) #объект odin
print(odin.atN)
dva = Chislo(2) #объект dva
print(dva.atN)
print(odin + dva)
tri = Chislo(3)
print(tri * dva)
"""

# pr3 __del__
"""
class Person:
    def __init__(self): # конструктор
        self.atName = 'Noname'
        print('PRIVET')

    def __del__(self): #деструктор вызывается последним, когда перестаете использовать объект
        print('POKA')

    def do_something(self):
        print(f'Do something {self.atName}!')

obj1 = Person() #__init__ вызывается когда создаете объект
obj1.do_something()
obj1.do_something()
obj1.do_something()
obj1.do_something()
obj1.do_something()
obj1.do_something()
obj1.do_something()
obj1.do_something()
obj2 = Person()
"""

# pr4 Магические методы сравнения
"""
class Animal:
    def __init__(self, name, age):
        self.atAge = age
        self.name = name

    def __gt__(self, other): #>
        if self.atAge > other.atAge:
            return f'{self.name} старше {other.name}'
        else:
            return f'{self.name} младше {other.name}'

    def __lt__(self, other): # <
        if self.atAge < other.atAge:
            return f'{other.name} больше {self.name}'
        else:
            return f'{other.name} младше {self.name}'



sobaka1 = Animal('Балто', 7)
sobaka2 = Animal('Шарик', 1)
print(sobaka1 > sobaka2)
print(sobaka1 < sobaka2)
#print(sobaka1 == sobaka2)
#print(sobaka1 != sobaka2)
#print(sobaka1 >= sobaka2)
#print(sobaka1 <= sobaka2)
"""
# pr5 Унарная операция для объектов класса
"""
class Animal:
    def __init__(self, name, mood='positive'):
        self.mood = mood
        self.name = name

    def __abs__(self):
        self.mood = 'positive'
        return Animal(self.name, self.mood)

sobaka = Animal('Герда', 'sad')
print(sobaka.mood)
sobaka = abs(sobaka)
print(sobaka.mood)
"""
# pr5.1
"""
sobaka = -7
print(sobaka)
sobaka = abs(sobaka)
print(sobaka)
"""

# pr6 Представление своих классов
"""
class Potion:
    def __init__(self, hp=0, mp=0):
        self.hp = hp
        self.mp = mp

    def __str__(self):
        if self.hp > 0 and self.mp <= 0:
            return 'Зелье здоровья'
        elif self.hp <= 0 and self.mp > 0:
            return 'Зелье маны'
        else:
            return "Зелье универсальное"
p1 = Potion(hp=50) #зелье лечения
p2 = Potion(mp=50) #зелье маны
p3 = Potion(hp=50, mp=50) #зелье лечения и маны
print(p1)
print(p2)
print(p3)

"""
# pr7 __str__
"""
class Chislo:
    def __init__(self, x):
        self.x = x

    def __str__(self): #благодоря этому методу можно выводить через print данные объекта
        return f'{self.x}'

ch1 = Chislo(1)
print(ch1)
"""

# pr7 Объект как список
"""
class FunctionalList:

    def __init__(self, values=None):
        if values is None:
            self.values = []
        else:
            self.values = values

    def __len__(self):
        return len(self.values)

    def __getitem__(self, key):
        # если значение или тип ключа некорректны, list выбросит исключение
        return self.values[key]

    def __setitem__(self, key, value):
        self.values[key] = value

    def __delitem__(self, key):
        del self.values[key]

    def __iter__(self):
        return iter(self.values)

    def __reversed__(self):
        return FunctionalList(reversed(self.values))

    def append(self, value):
        self.values.append(value)
    def head(self):
        # получить первый элемент
        return self.values[0]
    def tail(self):
        # получить все элементы после первого
        return self.values[1:]
    def init(self):
        # получить все элементы кроме последнего
        return self.values[:-1]
    def last(self):
        # получить последний элемент
        return self.values[-1]
    def drop(self, n):
        # все элементы кроме первых n
        return self.values[n:]
    def take(self, n):
        # первые n элементов
        return self.values[:n]


obj1 = FunctionalList([23, 54, 76, 12])
print(obj1)
print(obj1[2])
print(len(obj1))
obj1[0] = 100
print()
for i in obj1:
    print(i)
"""

# pr8 Основные арифимитические операции
"""
class Chislo:
    def __init__(self, n):
        self.atN = n

    def __add__(self, other):
        return self.atN + other.atN

    def __sub__(self, other):
        return self.atN - other.atN

    def __mul__(self, other):
        return self.atN * other.atN

    def __truediv__(self, other):
        return self.atN / other.atN

odin = Chislo(6)
dva = Chislo(3)
print(odin * dva)
print(odin + dva)
print(odin - dva)
print(odin / dva)
"""

# pr9 C помощью специальных методов создать новые объекты класса
"""
class Chislo:
    def __init__(self, n):
        self.atN = n

    def __add__(self, other):
        return self.atN + other.atN #ВОЗВРАЩАЕТСЯ ЧИСЛО

odin = Chislo(6) #Создание объекта odin класса Chislo
dva = Chislo(3) #Создание объекта dva класса Chislo
tri = odin + dva  #Создание объекта tri класса int 
print(isinstance(tri, Chislo)) # tri не является объектом класса Chislo
print(4 + 3) #Сложение вернуло целое число
print(isinstance(3 + 4, int))
print(isinstance(tri, int))
#chetire = tri + odin
"""
# pr10 C помощью специальных методов создать новые объекты класса v2
"""
class Chislo:
    def __init__(self, n):
        self.atN = n

    def __add__(self, other):
        return Chislo(self.atN + other.atN) #ВОЗВРАЩАЕТСЯ ОБЪЕКТ КЛАССА Chislo]

    def __str__(self):
        return f'{self.atN}'

odin = Chislo(6) #Создание объекта odin класса Chislo
dva = Chislo(3) #Создание объекта dva класса Chislo
tri = odin + dva  #Создание объекта tri класса Сhislo
print(isinstance(tri, Chislo))
print(isinstance(tri, int))
print(4 + 3) #Сложение вернуло целое число
print(isinstance(3 + 4, int))
chetire = odin + tri + dva
print(chetire)
"""
# pr11 Алхимия
"""
class Potion:
    def __init__(self, hp=0, mp=0):
        self.atHP = hp
        self.atMP = mp
        if self.atHP > 0 and self.atMP <= 0:
            name = 'Зелье здоровья'
        elif self.atHP <= 0 and self.atMP > 0:
            name = 'Зелье маны'
        else:
            name = "Зелье универсальное"
        self.atName = name

    def __add__(self, other):
        #Создается новое зелье с помощью двух зелий
        return Potion(self.atHP + other.atHP, self.atMP + other.atMP)

    def __str__(self):
        return f'Name:{self.atName}\nHP:{self.atHP}\nMP:{self.atMP}'

p1 = Potion(hp=10)
p2 = Potion(hp=10)
p4 = Potion(mp=10)
p3 = p1 + p2 #Создали новый объект класса
p5 = p4 + p3
print(p3)
print(p5)
"""
# pr11 Сравни рост детей
"""
class Chelovek:
    def __init__(self, r=0, name='Без имени'):
        self.rost = r
        self.name = name

    def __gt__(self, other):
        if self.rost > other.rost:
            print(f'{self.name} выше {other.name}')
        else:
            print(f'{self.name} не выше {other.name}')
        return self.rost > other.rost

    def __lt__(self, other):
        if self.rost < other.rost:
            print(f'{self.name} меньше {other.name}')
        else:
            print(f'{self.name} не меньше {other.name}')
        return self.rost < other.rost

d1 = Chelovek(170, "Billy")
d2 = Chelovek(160, "Bobby")
print(d1 > d2)
print(d1 < d2)
"""
# pr12 Вызов объекта как функцию (Вызываемые объекты)
"""
class Kvad_ur:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def __call__(self, x):
        return self.a * (x ** 2) + self.b * x + self.c

y = Kvad_ur(1, 2, 1) # x^2 + 2x + 1
otv = y(2)
print(otv)
"""
# pr13 Пример использования __index
"""
class Train:
    def __index__(self):
        return 0

t = Train()
dgsh = Train()

x = "ПОЕЗД"
print(x[t])
"""

# https://habr.com/ru/articles/186608/


'''

Напишите свой пример класса, где используются все магические методы пройденные 
на этой паре.


'''