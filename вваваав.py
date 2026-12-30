import json


class Agent:
    def __init__(self, name, codename, level):
        self.name = name
        self.codename = codename
        self.level = level

    def __str__(self):
        return f"Агент {self.name} (позивний: {self.codename}, рівень: {self.level})"

    def to_dict(self):
        return {
            "name": self.name,
            "codename": self.codename,
            "level": self.level,
        }


def save_agents(agents):
    data = [agent.to_dict() for agent in agents]
    with open("team.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_agents():
    with open("team.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    return [Agent(item["name"], item["codename"], item["level"]) for item in data]


team = [
    Agent("Олена Коваль", "Сокіл", 3),
    Agent("Тарас Мельник", "Тінь", 5),
    Agent("Ірина Савчук", "Іскра", 2),
]

save_agents(team)

loaded_team = load_agents()
for agent in loaded_team:
    print(agent)