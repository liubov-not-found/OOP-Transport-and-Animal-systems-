#Написать иерархию транспортных средств, используя наследование, инкапсуляцию, полиморфизм и абстракцию. Будем моделировать транспортную систему, где есть разные виды транспорта (автомобили, велосипеды, самолёты, корабли и поезда).

# Требования
# Создать абстрактный класс Transport, который будет представлять общее поведение транспорта.

# Должен содержать абстрактный метод move(), который будет реализован в дочерних классах.
# Должен содержать метод info(), который выводит информацию о транспорте.
# Должен содержать приватное свойство __speed и метод для его установки и получения.
# Создать несколько классов-наследников:
# Car (автомобиль)
# Bicycle (велосипед)
# Airplane (самолёт)
# Ship (корабль)
# Train (поезд)
# Каждый подкласс должен реализовать метод move() по-своему. Например, машина едет по дороге, велосипед движется по велодорожке, самолёт летит в воздухе, корабль плывёт по воде.

# Реализовать класс TransportStation, который управляет транспортными средствами.

# Должен хранить список всех видов транспорта.
# Должен уметь добавлять и удалять транспорт.
# Должен уметь вызывать метод move() у всех видов транспорта.

class Transport:
    def __init__(self, speed="Неизвестно"):
        self.__speed = speed   

    def set_speed(self, speed):
        self.__speed = speed   

    def get_speed(self):
        return self.__speed

    def move(self):
        raise NotImplementedError("Метод move() должен быть реализован в дочернем классе")

    def info(self):
        print(f"Транспорт: {self.__class__.__name__}, скорость: {self.__speed}")

class Car(Transport):
    def move(self):
        print("машина едет по дороге")

class Bicycle(Transport):
    def move(self):
        print("велосипед движется по велодорожке")

class Airplane(Transport):
    def move(self):
        print("самолёт летит в воздухе")

class Ship(Transport):
    def move(self):
        print("корабль плывёт по воде")

class Train(Transport):
    def move(self):
        print("поезд едет по рельсам")

class TransportStation:
    def __init__(self):
        self.transports = []  

    def add_transport(self, transport):
        self.transports.append(transport)

    def remove_transport(self, transport):
        if transport in self.transports:
            self.transports.remove(transport)

    def move_all(self):
        for transport in self.transports:
            transport.move()

    def info_all(self):
        for transport in self.transports:
            transport.info()

#Проверка
car = Car()
bicycle = Bicycle()
airplane = Airplane()
ship = Ship()
train = Train()

car.set_speed(60)
bicycle.set_speed(15)
airplane.set_speed(900)
ship.set_speed(40)
train.set_speed(120)

station = TransportStation()
station.add_transport(car)
station.add_transport(bicycle)
station.add_transport(airplane)
station.add_transport(ship)
station.add_transport(train)

station.info_all()
station.move_all()

# Домашнее задание:
# Создать абстрактный класс Animal:
# абстрактный метод make_sound(), который должен реализовать каждый потомок;
# поле name (имя животного, строка);
# инкапсулированное поле __age (возраст);
# методы get_age() и set_age(value) (проверка: возраст ≥ 0);
# метод info() для вывода информации о животном.
# Создать несколько подклассов:

# Lion → make_sound() возвращает "Ррррр!";
# Elephant → make_sound() возвращает "Тууу!";
# Parrot → make_sound() возвращает "Чирик-чирик!".
# Создать класс Zoo:

# хранит список животных;

# методы:

# add_animal(animal) — добавить животное в зоопарк
# remove_animal(name) — удалить по имени;
# show_animals() — вывести всех животных с их информацией;
# make_all_sounds() — заставить всех издать звук.

class Animal:
    def __init__(self, name, age=0):
        self.name = name         
        self.__age = age          

    def make_sound(self):
        raise NotImplementedError("Метод make_sound() должен быть реализован")

    def set_age(self, age):
        if age >= 0:
            self.__age = age

    def get_age(self):
        return self.__age

    def info(self):
        print(f"Животное: {self.name}, возраст: {self.__age}")

class Lion(Animal):
    def make_sound(self):
        print("Ррррр!")
class Elephant(Animal):
    def make_sound(self):
        print("Тууу!")
class Parrot(Animal):
    def make_sound(self):
        print("Чирик-чирик!")

class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def remove_animal(self, name):
        for animal in self.animals:
            if animal.name == name:
                self.animals.remove(animal)
                break

    def show_animals(self):
        for animal in self.animals:
            animal.info()

    def make_all_sounds(self):
        for animal in self.animals:
            animal.make_sound()

#Проверка
lion = Lion("Симба", 8)
elephant = Elephant("Дамбо", 12)
parrot = Parrot("Кеша", 6)

zoo = Zoo()
zoo.add_animal(lion)
zoo.add_animal(elephant)
zoo.add_animal(parrot)

zoo.show_animals()
zoo.make_all_sounds()