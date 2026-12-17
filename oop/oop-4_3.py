class Construction:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.descr()

    def descr(self):
        print(self.width, " * ", self.height)


class Window(Construction):
    def __init__(self, width, height, hardware):
        self.hardware = hardware
        super().__init__(width, height)
        
    def descr(self):
        print(self.hardware)


a = Window(1, 2, "Roto")

# Вопрос: при определении инита до объявления переменной Фурнитура выскакивет ошибка, потому что вызывается метод Описание() который должен печатать Фурнитуру, а ее еще нет. Кто тут виноват класс Окно или класс Конструкция?
