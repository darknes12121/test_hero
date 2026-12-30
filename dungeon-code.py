from enemies import Boss, Enemy
from heroes import Mage, Warrior
from items import Potion

def test_hp_cannot_go_below_zero():
    enemy = Enemy("Гоблін", 50, 5)
    enemy.take_damage(999)
    assert enemy.hp == 0
    assert not enemy.is_alive()

def test_hp_cannot_exceed_maximum():
    hero = Warrior("Byte")
    hero.hp = 10 ** 6
    assert hero.hp == hero.max_hp

def test_warrior_stats_are_in_class_range():
    hero = Warrior("Byte")
    assert 110 <= hero.max_hp <= 140
    assert 10 <= hero.attack <= 16

def test_hit_reduces_target_hp():
    hero = Warrior("Byte")
    target = Enemy("Опудало", 1000, 0)
    damage = hero.hit(target)
    assert target.hp == 1000 - damage

def test_mage_special_spends_mana():
    mage = Mage("Nova")
    target = Enemy("Опудало", 1000, 0)
    mage.special(target)
    assert mage.mana == 20

def test_potion_heals_hero():
    hero = Warrior("Byte")
    hero.hp = 10
    hero.inventory.add(Potion("Мале зілля", 30))
    hero.inventory.use_potion(hero)
    assert hero.hp == 40
