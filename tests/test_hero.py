from hero import Hero, Warrior


def test_attack_reduces_target_hp():
    attacker = Hero(name="Лицар", hp=100, max_hp=100, damage=20)
    target = Hero(name="Гоблін", hp=50, max_hp=50, damage=5)

    attacker.attack(target)

    assert target.hp == 30


def test_hp_does_not_become_negative():
    attacker = Hero(name="Паладин", hp=100, max_hp=100, damage=120)
    target = Hero(name="Скелет", hp=40, max_hp=40, damage=10)

    attacker.attack(target)

    assert target.hp == 0


def test_potion_heals_hero():
    hero = Hero(name="Маг", hp=40, max_hp=100, damage=15)

    hero.heal(30)

    assert hero.hp == 70


def test_hp_does_not_exceed_max():
    hero = Hero(name="Маг", hp=80, max_hp=100, damage=15)

    hero.heal(50)

    assert hero.hp == 100


def test_warrior_special_ability():
    warrior = Warrior(name="Берсерк", hp=100, max_hp=100, damage=25)
    target = Hero(name="Орк", hp=100, max_hp=100, damage=15)

    warrior.power_strike(target)

    assert target.hp == 50