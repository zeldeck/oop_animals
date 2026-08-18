class Animals:
    def __init__(self, name, size, color):
        self.name = name  
        self.size = size  
        self.color = color  

    def properties(self):
        print(f'Животное по кличке "{self.name}", размер: {self.size}, цвет: {self.color}.')

class Cow(Animals):
    def __init__(self, name, size, color, character):
        super().__init__(name, size, color)
        self.character = character

    def properties(self):
        super().properties()
        print(f'Характер: {self.character}.')

burenka = Cow("Буренка", "большой", "пятнистый", "добродушный")
burenka.properties()

class Dogs(Animals):
    def __init__(self, name, size, color, voice):
        super().__init__(name, size, color)
        self.voice = voice
        
    def properties(self):  
        super().properties()
        print(f'Голос: {self.voice}.')

# Проверяем работу
tuzik = Dogs("Тузик", "средний", "серый", "звонкий") 
tuzik.properties()

class Cats(Animals):
    def __init__(self, name, size, color, like_fish=True):
        # Передаем общие свойства (кличку, размер, цвет) в родительский класс
        super().__init__(name, size, color)
        # Добавляем уникальное булево свойство кошки
        self.like_fish = like_fish

    # Переопределяем метод voice специально для кошки
    def properties(self):  
        super().properties()
        fish_text = "Да" if self.like_fish else "Нет"
        print(f'Любит рыбку: "{fish_text}".')

murka = Cats("Мурка", "небольшой", "белый", True)
murka.properties()