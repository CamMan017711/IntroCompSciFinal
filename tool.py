# tool.py
from graphics import *

class Tool:
    def __init__ (self, moneybonus, rectangle):
        self.moneybonus = moneybonus
        self.rectangle = rectangle
        self.center = Point((rectangle.getP1().getX() + rectangle.getP2().getX())/2, (rectangle.getP1().getY() + rectangle.getP2().getY())/2)
        self.image = Image(self.center)

    def draw(self, graphicsWindow):
        if(not self.image.canvas):
            self.image.draw(graphicsWindow)

    def clicked(self, mouse):
        mouseX = mouse.getX()
        mouseY = mouse.getY()
        topLeftX = self.rectangle.getP1().getX()
        topLeftY = self.rectangle.getP1().getY()
        botRightX = self.rectangle.getP2().getX()
        botRightY = self.rectangle.getP2().getY()
        if(mouseX >= topLeftX and
            mouseX <= botRightX and
            mouseY >= topLeftY and
            mouseY <= botRightY and
            self.image.canvas):
            return True
        return False