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

class Book:
    def __init__(self, title, author, pages, year):
        self.title = title
        self.author = author
        self.pages = pages
        self.year = year


class DigitBook(Book):
    def __init__(self, title, author, pages, year, size, frm):
        super().__init__(title, author, pages, year)
        self.size = size
        self.frm = frm


a = DigitBook("aaa", "bbb", 10, 1976, 32, "ccc")
print(a.__dict__)

# выводы из урока 21.12.2026
# все классы неявно являются объектами от класса type
# все классы неявно наследуются от класса object
# атрибут __mro__ выводит цепочку наследования до базового класса object
# родительский инит не должен вызывать методы которые дочерний класс может переопределить.
