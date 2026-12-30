class Agent:

  def __init__(self, name, codename, level):
    self.name = name
    self.codename = codename
    self.level = level

  def introduce(self):
    print(f"Ім'я: {self.name} | Кодове ім'я: {self.codename} | Рівень: {self.level}")

agents = [
    Agent("Олена Бондаренко", "Фенікс", 2),
    Agent("Максим Савченко", "Привид", 4),
    Agent("Ірина Мельник", "Валькірія", 1),
]

print("--- Початковий склад штабу ---")
for agent in agents:
  agent.introduce()

agents[0].level = 5

print("\n--- Після підвищення рівня першого агента ---")
for agent in agents:
  agent.introduce()

codenames = [agent.codename for agent in agents]
print("\nКодові імена всіх агентів:", codenames)