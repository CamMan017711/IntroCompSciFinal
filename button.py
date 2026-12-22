# button. py

from graphics import *

class RectangleButton():
    def __init__(self, topLeftPoint, width, height, fileName):
        self.image = Image(Point(topLeftPoint.getX() + width / 2, topLeftPoint.getY() + height / 2), fileName)
        self.topLeftX = topLeftPoint.getX()
        self.topLeftY = topLeftPoint.getY()
        self.width = width
        self.height = height
    
    def undraw(self):
        if(self.image.canvas):
            self.image.undraw()

    def draw(self, window):
        if(self.image.canvas):
            return
        self.image.draw(window)

    def clicked(self, mouse):
        x = mouse.getX()
        y = mouse.getY()
        if(
            self.image.canvas and
            x >= self.topLeftX and
            x <= self.topLeftX + self.width and
            y >= self.topLeftY and
            y <= self.topLeftY + self.height
        ):
            return True
        return False

class CircleButton():
    def __init__(self, center, radius, fileName):
        self.image = Image(center, fileName)
        self.centerX = center.getX()
        self.centerY = center.getY()
        self.radius = radius
    
    def undraw(self):
        if(self.image.canvas):
            self.image.undraw()

    def draw(self, window):
        if(self.image.canvas):
            return
        self.image.draw(window)

    def clicked(self, mouse):
        x = mouse.getX()
        y = mouse.getY()
        if(
            self.image.canvas and
            (x - self.centerX) ** 2 + (y - self.centerY) ** 2 <= self.radius ** 2
        ):
            return True
        return False