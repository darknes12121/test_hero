class Agent:
    def __init__(self, name, codename, level):
        self.name = name
        self.codename = codename
        self.level = level

    def introduce(self):
        print(f"Агент {self.codename} (Рівень: {self.level}) на зв'язку.")


class Spy(Agent):
    def __init__(self, name, codename, level, cover_name):
        super().__init__(name, codename, level)
        self.cover_name = cover_name

    def disguise(self):
        print(f"Шпигун {self.codename} діє під прикриттям як {self.cover_name}.")


class Hacker(Agent):
    def hack_system(self):
        print(f"Хакер {self.codename} зламав систему безпеки головного сервера.")


class Analyst(Agent):
    def analyze_data(self):
        print(f"Аналітик {self.codename} розшифрував перехоплені дані.")


spy = Spy("Олена Коваль", "Тінь", 4, "журналістка Марія")
hacker = Hacker("Максим Бойко", "ZeroCool", 5)
analyst = Analyst("Ігор Мельник", "Оракул", 3)

team = [spy, hacker, analyst]

for member in team:
    member.introduce()

spy.disguise()
hacker.hack_system()
analyst.analyze_data()