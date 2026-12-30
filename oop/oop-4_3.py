# class Construction:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#         self.descr()

#     def descr(self):
#         print(self.width, " * ", self.height)


# class Window(Construction):
#     def __init__(self, width, height, hardware):
#         self.hardware = hardware
#         super().__init__(width, height)
        
#     def descr(self):
#         print(self.hardware)


# a = Window(1, 2, "Roto")

# Вопрос: при определении инита до объявления переменной Фурнитура выскакивет ошибка, потому что вызывается метод Описание() который должен печатать Фурнитуру, а ее еще нет. Кто тут виноват класс Окно или класс Конструкция?


# class SmartPhone:
#     pass


# class IPhone(SmartPhone):
#     pass

# print(IPhone.__mro__)

# -------------------------------------------------
# task 3

# class Book:
#     def __init__(self, title, author, pages, year):
#         self.title = title
#         self.author = author
#         self.pages = pages
#         self.year = year


# class DigitBook(Book):
#     def __init__(self, title, author, pages, year, size, frm):
#         super().__init__(title, author, pages, year)
#         self.size = size
#         self.frm = frm


# a = DigitBook("aaa", "bbb", 10, 1976, 32, "ccc")
# print(a.__dict__)

# выводы из урока 21.12.2026
# все классы неявно являются объектами от класса type
# все классы неявно наследуются от класса object
# атрибут __mro__ выводит цепочку наследования до базового класса object
# родительский инит не должен вызывать методы которые дочерний класс может переопределить.
# в родителя выносится не то что повторяется у потомков, а то что верно как для родителя так и для потомка


# --------------------------------
# task 4

# class Thing:
#     def __init__(self, name, weight):
#         self.name = name
#         self.weight = weight


# class ArtObject(Thing):
#     def __init__(self, name, weight, author, date):
#         super().__init__(name, weight)
#         self.author = author
#         self.date = date


# class Computer(Thing):
#     def __init__(self, name, weight, memory, cpu):
#         super().__init__(name, weight)
#         self.memory = memory
#         self.cpu = cpu


# class Auto(Thing):
#     def __init__(self, name, weight, dims):
#         super().__init__(name, weight)
#         self.dims = dims


# class Mercedes(Auto):
#     def __init__(self, name, weight, dims, model, old):
#         super().__init__(name, weight, dims)
#         self.model = model
#         self.old = old


# class Toyota(Auto):
#     def __init__(self, name, weight, dims, model, wheel):
#         super().__init__(name, weight, dims)
#         self.model = model
#         self.wheel = wheel


# a_o = ArtObject("a_o_name", 1, "a_o_author", 11)
# print(a_o.__dict__)
# c = Computer("c_name", 2, 22, "c_cpu")
# print(c.__dict__)
# m = Mercedes("m_mercedes", 3, (33, 333, 3333), "c_model", 33333)
# print(m.__dict__)
# t = Toyota("t_toyota", 4, (44, 444, 4444), "t_model", True)
# print(t.__dict__)
# a = Auto("a_auto", 5, (55, 555, 5555))
# print(a.__dict__)


# --------------------------------------


# task 5

# a = ["aaa", "bbb"]
# print(a)
# a.remove("aaa")
# print(a)
# a.remove("c")

class SellItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Flat(SellItem):
    def __init__(self, name, price, size, rooms):
        super().__init__(name, price)
        self.size = size
        self.rooms = rooms


class House(SellItem):
    def __init__(self, name, price, material, square):
        super().__init__(name, price)
        self.material = material
        self.square = square


class Land(SellItem):
    def __init__(self, name, price, square):
        super().__init__(name, price)
        self.square = square


class Agency:
    def __init__(self, name):
        self.name =name
        self.lst_obj = []

    def add_object(self, obj):
        self.lst_obj.append(obj)

    def remove_object(self, obj):
        self.lst_obj.remove(obj)

    def get_objects(self):
        return self.lst_obj


ag = Agency("roga i kopita")
f1 = Flat("flat 3r", 100, 60, 3)
f2 = Flat("flat 3r", 100, 60, 3)
ag.add_object(f1)
ag.add_object(f2)
print(ag.get_objects())
ag.remove_object(f2)
print(ag.get_objects())