class Event:
    def __init__(self, title, date):
        self.title = title
        self.date = date
    def show(self):
        print(f"Событие: {self.title}")
        print(f"Дата: {self.date}")
    def get_info(self):
        return f"Событие: {self.title}, Дата: {self.date}"

class Training(Event):
    def __init__(self, title, date, coach):
        super().__init__(title, date)
        self.coach = coach
    def show(self):
        print(f"Тренировка: {self.title}")
        print(f"Дата: {self.date}")
        print(f"Тренер: {self.coach}")
    def get_info(self):
        return f"Тренировка: {self.title}, Дата: {self.date}, Тренер: {self.coach}"

class Birthday(Event):
    def __init__(self, title, date, person):
        super().__init__(title, date)
        self.person = person
    def show(self):
        print(f"День рождения: {self.title}")
        print(f"Дата: {self.date}")
        print(f"Именинник: {self.person}")
    def get_info(self):
        return f"День рождения: {self.title}, Дата: {self.date}, Именинник: {self.person}"

class OnlineEvent(Event):
    def __init__(self, title, date, link):
        super().__init__(title, date)
        self.link = link
    def show(self):
        print(f"Онлайн-событие: {self.title}")
        print(f"Дата: {self.date}")
        print(f"Ссылка: {self.link}")
    def get_info(self):
        return f"Онлайн-событие: {self.title}, Дата: {self.date}, Ссылка: {self.link}"

events = [
    Training("Python", "10.07.2026", "Иван"),
    Birthday("День рождения", "15.07.2026", "Олена"),
    OnlineEvent("Вебинар", "20.07.2026", "https://meet.com"),
    Event("Конференция", "25.07.2026")
]

print("Метод show()")
for event in events:
    event.show()
    print()

print("Метод get_info()")
for event in events:
    print(event.get_info())