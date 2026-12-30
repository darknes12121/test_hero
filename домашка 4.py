class Mission:
    def __init__(self, name, difficulty, reward):
        self.name = name
        self.difficulty = difficulty
        self.reward = reward

    def __str__(self):
        return f"«{self.name}» (Складність: {self.difficulty}, Нагорода: {self.reward})"


class Agent:
    agency = "Штаб «Фенікс»"

    def __init__(self, name, codename, level):
        self.name = name
        self.codename = codename
        self.level = level
        self.mission = None

    # 4. Рядкове представлення картки агента
    def __str__(self):
        return f"Агент {self.codename} ({self.name}) | {self.agency} | Рівень доступу: {self.level}"

    def take_mission(self, mission):
        if self.level >= mission.difficulty:
            self.mission = mission
            print(f"[УСПІХ] Агент {self.codename} отримав місію {mission.name}.")
        else:
            print(f"[ВІДМОВА] Рівень агента {self.codename} ({self.level}) занизький для місії «{mission.name}» (потрібен {mission.difficulty}).")


agent1 = Agent("Олександр Коваль", "Сокіл", 2)
agent2 = Agent("Марія Бойко", "Валькірія", 5)
agent3 = Agent("Тарас Мельник", "Привид", 9)

mission1 = Mission("Тиха тінь", 2, 150)
mission2 = Mission("Перехоплення сигналу", 6, 500)
mission3 = Mission("Злам головного сервера", 8, 950)

print("--- ПРОЦЕС ВИДАЧІ МІСІЙ ---")
agent1.take_mission(mission1)
agent2.take_mission(mission2)
agent3.take_mission(mission3)

print("\n--- ПІДСУМКОВИЙ ЗВІТ ---")
agents = [agent1, agent2, agent3]
for agent in agents:
    print(agent)
    print(f"Поточна місія: {agent.mission}\n")