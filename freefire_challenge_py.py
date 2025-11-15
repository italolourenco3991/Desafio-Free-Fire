"""
Desafio Free Fire em Python
Mini jogo textual: Simulação de combate 1v1 com armas, precisão e dano aleatório.
"""
import random
import time

class Player:
    def __init__(self, name, hp=200):
        self.name = name
        self.hp = hp
        self.weapon = None

    def is_alive(self):
        return self.hp > 0

    def equip_weapon(self, weapon):
        self.weapon = weapon

    def attack(self, target):
        if not self.weapon:
            return f"{self.name} está desarmado!"

        hit_chance = random.randint(1, 100)
        if hit_chance <= self.weapon.accuracy:
            damage = random.randint(self.weapon.damage_min, self.weapon.damage_max)
            target.hp -= damage
            return f"{self.name} acertou {target.name} causando {damage} de dano!"
        else:
            return f"{self.name} errou o tiro!"

class Weapon:
    def __init__(self, name, accuracy, damage_min, damage_max):
        self.name = name
        self.accuracy = accuracy
        self.damage_min = damage_min
        self.damage_max = damage_max

# Armas estilo Free Fire
weapons = [
    Weapon("MP40", 75, 18, 30),
    Weapon("M4A1", 65, 22, 35),
    Weapon("AWM", 55, 80, 120),
    Weapon("FAMAS", 70, 20, 32)
]


def choose_weapon(player):
    weapon = random.choice(weapons)
    player.equip_weapon(weapon)
    print(f"{player.name} equipou {weapon.name} (Precisão: {weapon.accuracy}%)")


def battle(player1, player2):
    round_n = 1
    print("=== Início do Combate Free Fire ===")

    choose_weapon(player1)
    choose_weapon(player2)

    while player1.is_alive() and player2.is_alive():
        print(f"\n--- Round {round_n} ---")
        print(player1.attack(player2))
        if not player2.is_alive(): break
        print(player2.attack(player1))

        print(f"{player1.name}: {player1.hp} HP | {player2.name}: {player2.hp} HP")

        time.sleep(1)
        round_n += 1

    winner = player1 if player1.is_alive() else player2
    print(f"\n🏆 {winner.name} venceu o duelo!")


if __name__ == "__main__":
    p1 = Player("Jogador 1")
    p2 = Player("Jogador 2")

    battle(p1, p2)
