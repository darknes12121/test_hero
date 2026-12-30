def show_arsenal(agent, *gadgets):
    print(f"=== Арсенал агента: {agent} ===")
    for gadget in gadgets:
        print(f"- {gadget}")
    print(f"Загальна кількість гаджетів: {len(gadgets)}\n")

show_arsenal("Агент 007", "Лазерний годинник", "Димова шашка", "Мікрокамера")

show_arsenal("Агент Ітан", "Маска-хамелеон", "Присоски для скла", "Міні-дрон", "Дешифратор", "Трос")