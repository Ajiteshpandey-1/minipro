import random
snakes={95:28,56:4}
ladders={2:59,67:97}
class Player():
    def __init__(self,name):
        self.name=name
        self.position=0
    def move(self,moves):
        self.position+=moves
        
        if self.position > 100:
            self.position -= moves
            print("Need exact number to reach 100!")
            return
        
        if self.position in snakes:
            print("snake bite you !!!!!!!")
            self.position=snakes[self.position]
        if self.position in ladders:
            print("yayyyy you got a ladderr !!!!!!!!")
            self.position=ladders[self.position]

class Dice():
    def roll(self):
        return (random.randint(1,6))
    
player=Player("ajitesh")
dice=Dice()

while player.position  <100:
    input("enter to roll dice ")
    dice_val =dice.roll()
    print("Dice",dice_val)
    player.move(dice_val)
    print("position : ",player.position)

    if player.position ==100:
        print("you won")
        break

