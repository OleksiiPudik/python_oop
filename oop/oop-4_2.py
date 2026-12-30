# class SmartPhone:
#     pass


# class IPhone(SmartPhone):
#     pass


# phone = IPhone()
# print(issubclass(phone, SmartPhone))


# -------------------------------

# tasc 3

# class ListInteger(list):
#     def __init__(self, iterable):
#         for i in iterable:
#             self.append(i)

#     def append(self, object):
#         if isinstance(object, bool) or not isinstance(object, int):
#             raise TypeError("можно передавать только целочисленные значения")
        
#         return super().append(object)

#     def __setitem__(self, key, value):
#         if isinstance(value, bool) or not isinstance(value, int):
#             raise TypeError("можно передавать только целочисленные значения")
        
#         return super().__setitem__(key, value)


# s = ListInteger((1, 2, 3))
# s[1] = 20
# print(s)

# ----------------------------------------

# tasc 4

# class Thing:
#     def __init__(self, name, price, weight):
#         self.name = name
#         self.price = price
#         self.weight = weight

#     def __hash__(self):
#         return hash((self.name, self.price, self.weight))

#     def __eq__(self, value):
#         if not isinstance(value, Thing):
#             return False
        
#         return (self.name, self.price, self.weight) == (value.name, value.price, value.weight)


# class DictShop(dict):
#     def __init__(self, iterable=None):
#         if iterable is None:
#             iterable = {}
            
#         if not isinstance(iterable, dict):
#             raise TypeError("аргумент должен быть словарем")

#         for k, v in iterable.items():
#             self[k] = v

#     def __setitem__(self, key, value):
#         if not isinstance(key, Thing):
#             raise TypeError("ключами могут быть только объекты класса Thing")
        
#         return super().__setitem__(key, value)
        

# def a(b={}):
#     b[len(b)] = 1
#     return b

# print(a())
# print(a())

# th_1 = Thing("Laptop", 111, 222.22)
# th_2 = Thing("Book", 33, 44)
# dict_things = DictShop({1: th_1})
# print(dict_things)
# dict_things[th_1] = th_1
# dict_things[th_2] = th_2

# for x in dict_things:
#     print(x.name)


# dict_things[1] = th_1


    

# thing1 = Thing("name_1", 1, 2)
# thing2 = Thing("name_2", 3, 4)
# dict_things = DictShop({thing1: thing1, thing2: thing2})

# d = {}
# # print(Thing.__hash__)
# d[thing1] = thing1
# d[thing2] = thing2
# print(len(d))
# print("abc" == 5)
# print([1, 2] == 5)
# print((1, 2) == 5)

# class A:
#     pass


# obj = A()
# obj.bb = 5
# print(obj.__dict__)
# obj.__dict__['bb'] = 6
# print(obj.__dict__)
# print(obj.bb)

# class C(dict):
#     x = 1
#     pass


# obj = C()
# obj.dd = 7
# obj['dd'] = 5
# print(obj.__dict__)
# print(obj)
# print(obj.x)
# obj['x'] = 2
# print(obj['x'])


# class E(dict):
#     def __setitem__(self, key, value):
#         print("call func Setitem")
#         return super().__setitem__(key, value)
    

# obj_e = E({3: 3, 4: 4})
# obj_e[1] = 1
# obj_e[2] = 2
# print(obj_e)
# Вывод для DictShop: проверка в __setitem__ не защищает словарь который передается при создании экземпляра. 
# при создании экземпляра отрабатывает __init__ который обходит __setitem__. поэтому проверку нужно писать две проверки
# одну в __init__ а другую в __setitem__.

# --------------------------------------------

# tasc 5

# class Protists:
#     def __init__(self, name, weight, old):
#         super().__init__()
#         self.name = name
#         self.weight = weight
#         self.old = old


# class Plants(Protists):
#     pass


# class Mosses(Plants):
#     pass


# class Flowering(Plants):
#     pass


# class Animals(Protists):
#     pass


# class Worms(Animals):
#     pass


# class Mammals(Animals):
#     pass


# class Human(Mammals):
#     pass


# class Monkeys(Mammals):
#     pass


# class Monkey(Monkeys):
#     pass


# class Person(Human):
#     pass


# class Flower(Flowering):
#     pass


# class Worm(Worms):
#     def __init__(self, name, weight, old):
#         super().__init__(name, weight, old)


# print(issubclass(Monkey, Animals))


# lst_objs = [Monkey("мартышка", 30.4, 7), Monkey("шимпанзе", 24.6, 8), Person("Балакирев", 88, 34), Person("Верховный жрец", 67.5, 45), Flower("Тюльпан", 0.2, 1), Flower("Роза", 0.1, 2), Worm("червь", 0.01, 1), Worm("червь 2", 0.02, 1)]

# lst_animals = [i for i in lst_objs if isinstance(i, Animals)]
# lst_plants = [i for i in lst_objs if isinstance(i, Plants)]
# lst_mammals = [i for i in lst_objs if isinstance(i, Mammals)]

# print(lst_animals)
# print(lst_plants)
# print(lst_mammals)

# w1 = Worm("worm1", 0.0001, 0.5)
# print(w1.__dict__)


# -----------------------------

# task 6

# print(tuple({"a": 1, "b": 2}))
# print(tuple("qwerty"))

# class Tuple(tuple):
#     def __add__(self, value):
#         return Tuple(super().__add__(tuple(value)))

# t = Tuple([1, 2, 3])
# print(t)
# t = t + "Python"
# print(type(t))
# t = (t + "Python") + "OOP"
# print(t)
# print(type(Tuple([1, 2, 3])))
# t = Tuple([1, 2]) + {"a": 1, "b": 2} + {5, 6}
# print(t)



# -----------------------------------------

# task 7

# class VideoItem:
#     def __init__(self, title, descr, path):
#         self.title = title
#         self.descr = descr
#         self.path = path
#         self.rating = VideoRating()


# class VideoRating:
#     def __init__(self):
#         self.__rating = 0

#     @property
#     def rating(self):
#         return self.__rating

#     @rating.setter
#     def rating(self, rating):
#         if isinstance(rating, bool) or not isinstance(rating, int) or not rating in range(0, 6):
#             raise ValueError("неверное присваиваемое значение")

#         self.__rating = rating


# v = VideoItem("some title", "some descr", "some path")
# print(v.rating.rating)
# v.rating.rating = -1
# print(v.rating.rating)


# -------------------------------

# task 9

# class IteratorAttrs:
#     def __iter__(self):
#         pass

# вопросы:
# 1. что выдается на каждой итерации (ответ есть в условии) -должно возвращаться кортеж (имя атрибута, значение)
# 2. можно решить 2мя путями:__iter__ + __next__ или только через __iter__ как функцию генератор.
# урок 3.9
# просмотреть мои задания, клод советует:
# oop-3_9.py — Counter, Stack, Person с __iter__/__next__, и TableValues с отдельным TableIterator. В 3.9 ты сам разделил итерируемый объект и итератор и проверял это через iter(table) is iter(table);


# class IteratorAttrs:
#     def __iter__(self):
#         # self.count = 0
#         return iter(self.__dict__.items())

#     # def __next__(self):
#     #     if self.count > len(self.__dict__):
#     #         raise StopIteration

#     #     self.count += 1
#     #     return self.__dict__.items()


# class SmartPhone(IteratorAttrs):
#     def __init__(self, model, size, memory):
#         self.model = model
#         self.size = size
#         self.memory = memory


# phone = SmartPhone("A10", (10, 30), "20GB")


def example():
    print("first")
    yield "yield_1"
    print("second")
    yield "yield_2"
    print("third")
    yield "yield_3"


res = example()
next(res)
next(res)
for i in res:
    print(i)
# print(next(res))
# print(next(res))
# print(next(res))
# print(next(res))



# 1. прогнать yield со значениями
# 2. при таком же генераторе в for куда девается StopIteration
# 3. три варианта __iter__ из подвига 9: кто хранит позицию перебора.

# Итого по yield
# 1. вызов функции с yield создает объект-генератор. 
# 2. при вызове __next__ генератор доходит до первого yield, возвращает то что в нем и yield ставит генератор на паузу до вызова следующего __next__, следующий __next__ начинает с того места где была пауза.
# 3. StopIteration ловит цикл который идет по итерируемому объекту, но это исключение можно ловить самостоятельно и делать какие-то действия, для этого используется try/except вокруг next() (это я не проверял эксперементально, нужно обязательно проверить). StopIteration выбрасывается когда заканчивается тело функции-генератора.
# 4. позиция паузы хранится в объекте-генераторе как саму функцию в остановленном виде (место паузы плюс все локальные переменные)
# 5. при использовании метода remove() для удаления элемента из списка, пайтон использует __eq__ для нахождения нужного элемента (первое вхождение), если нужно чтобы удалялся элемент по нужным нам параметрам, напримет если в списке экземпляры класса то хотелось бы удалять по каким-то известным атрибутам этого экземпляра, то нужно переопределить __eq__. без переопределенного __eq__ объект равен только самому себе, удаляется именно переданный объект.