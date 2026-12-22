# cardpack.py

from graphics import *
from button import *
from random import *

class CardPack:
    def __init__ (self, cost, totalmoney, rarity, cards, filename, rectangle):
         self.cost = cost
         self.totalmoney = totalmoney
         self.rarity = rarity
         self.cards = cards
         self.filename = filename
         self.rectangle = rectangle
         self.center = Point((rectangle.getP1().getX() + rectangle.getP2().getX())/2, (rectangle.getP1().getY() + rectangle.getP2().getY())/2)
         self.image = Image(self.center, filename)

    def drawcard(self, graphwin):
        if(self.image.canvas):
                return
        self.image.draw(graphwin)

    def undrawcard(self):
         if(self.image.canvas):
              self.image.undraw()

    def purchased(self, cost, totalmoney, mouse, cards):
        mouseX = mouse.getX()
        mouseY = mouse.getY()
        topLeftX = self.rectangle.getP1().getX()
        topLeftY = self.rectangle.getP1().getY()
        botRightX = self.rectangle.getP2().getX()
        botRightY = self.rectangle.getP2().getY()
        if(mouseX >= topLeftX and mouseX <= botRightX and mouseY >= topLeftY and mouseY <= botRightY and self.image.canvas):
            if(cost > totalmoney):
                print("cant purchase")
            if(cost <= totalmoney):
                return random.choice(cards)
                
                
                 
            


        

