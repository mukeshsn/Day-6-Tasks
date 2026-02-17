class Enemy:
    def behave(self):
        raise NotImplementedError

class Zombie(Enemy):
    def behave(self):
        print("Zombie attacks slowly")

class Alien(Enemy):
    def behave(self):
        print("Alien attacks rapidly")

class GameLoop:
    def interact(self, enemy: Enemy):
        enemy.behave()
