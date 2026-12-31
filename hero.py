class Hero:
    def __init__(self, name: str, hp: int, max_hp: int, damage: int):
        self.name = name
        self.hp = hp
        self.max_hp = max_hp
        self.damage = damage

    def attack(self, target: "Hero") -> None:
        target.hp -= self.damage
        if target.hp < 0:
            target.hp = 0

    def heal(self, amount: int) -> None:
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp


class Warrior(Hero):
    def power_strike(self, target: Hero) -> None:
        """Особлива здібність: завдає подвійної шкоди."""
        target.hp -= self.damage * 2
        if target.hp < 0:
            target.hp = 0