class Character:
    def attack(self):
        raise NotImplementedError

class Warrior(Character):
    def attack(self):
        print("Warrior attacks with sword")

class Mage(Character):
    def attack(self):
        print("Mage casts spell")
