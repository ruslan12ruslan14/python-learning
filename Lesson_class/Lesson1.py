class Mob:
    def __init__(self, name, HP):
        self.name = name
        self.HP = HP
    def show_info(self):
        print(self.name)
        print(self.HP)
    def take_damage(self, damage):
        self.HP -= damage
    def heal_hp(self,heal):
        self.HP += heal
    def attack(self,target,damage):
        target.take_damage(damage)

zombie = Mob("zombie", 20)
skelet = Mob("skelet", 15)
zombie.attack(skelet, 6)
skelet.attack(zombie, 4)
zombie.show_info()
skelet.show_info()