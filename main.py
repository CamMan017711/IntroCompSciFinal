from graphics import *
from button import *
from cardpack import *
from tool import *

###################
# Variable setups #
###################

window = GraphWin("LooksmaxxerClicker", 1200, 700)

TotalMoney = 0
AscensionPoints = 0
MoneyPerClick = 1
MoneyString = Text(Point(600, 100), str(TotalMoney))
currentTab = "clav"

borderLines = [
    Line(Point(200, 400), Point(950, 400)),
    Line(Point(200, 400), Point(200, 600)),
    Line(Point(200, 600), Point(950, 600)),
    Line(Point(950, 400), Point(950, 600)),
]

diffShopBoxes = [
    RectangleButton(Point(280, 410), 150, 50, "./images/Shop1.png" ), #clavbutton
    RectangleButton(Point(480, 410), 150, 50, "./images/Shop1.png" ), #toolbutton
    RectangleButton(Point(680, 410), 150, 50, "./images/Shop1.png" ), #cardpackbutton
]

clavButtons = [ 
    RectangleButton(Point(280, 500), 50, 50, "./images/Shop2.png"),
]

toolButtons = [
    RectangleButton(Point(280, 500), 50, 50, "./images/Shop2.png"),
]

cardpackButtons = [
    RectangleButton(Point(280, 500), 50, 50, "./images/Shop2.png"),
]


LooksMaxxerPacks = [

]

clavicular = [
    [
        "clavicular1",
        CircleButton(Point(600, 250), 50, "./images/clav1.png"),
        1,
        0,
        True, #on screen
        True #purchased
    ],
    [
        "clavicular2",
        CircleButton(Point(600, 250), 50, "./images/Shop1.png"),
        4,
        50, 
        False,
        False
    ]
]
'''
tool = [
    [
        "golfball",
        Tool(2, RectangleButton(Point(400, 300), 50, 20, "./images/golfball.png")),
    
    ]
]
'''    
################
# function def #
################
def initialsetup():
    clavicular[0][1].draw(window)
    MoneyString.draw(window)
    MoneyString.setSize(30)
    MoneyString.setStyle('bold')
    MoneyString.setTextColor('green')
    for line in borderLines:
        line.draw(window)
        line.setWidth(2)
    for box in diffShopBoxes:
        box.draw(window)
    for button in clavButtons:
        button.draw(window)


def update():
    mouse = window.checkMouse()
    if(mouse):
        for clav in clavicular:
            if(clav[1].clicked(mouse) and clav[3] and clav[4]):
                bonesmashed()
        shopWindowChange(mouse)

def calculateBoneSmash():
    global MoneyPerClick, TotalMoney, MoneyString
    moneyEarned = clavicular[0][2] * MoneyPerClick
    TotalMoney += moneyEarned
    MoneyString.setText(str(TotalMoney))

def bonesmashed():
    calculateBoneSmash()

def buyClavButton(clavName, mouse):
    for clav in clavButtons:
        if clav.clicked(mouse) and clavicular[1][3] <= TotalMoney:



        
def shopWindowChange(mouse):
    global currentTab

    if(diffShopBoxes[0].clicked(mouse) and currentTab != "clav"):
        currentTab = "clav"
        for button in clavButtons:
            button.draw(window)
        for button in toolButtons:
            button.undraw()
        for button in cardpackButtons:
            button.undraw()

    elif(diffShopBoxes[1].clicked(mouse) and currentTab != "tool"):
        currentTab = "tool"
        for button in clavButtons:
            button.undraw()
        for button in toolButtons:
            button.draw(window)
        for button in cardpackButtons:
            button.undraw()

    elif(diffShopBoxes[2].clicked(mouse) and currentTab != "card"):
        currentTab = "card"
        for button in clavButtons:
            button.undraw()
        for button in toolButtons:
            button.undraw()
        for button in cardpackButtons:
            button.draw(window)
    


##############
# setup code #
#############
initialsetup()


while(True):
    update()
    