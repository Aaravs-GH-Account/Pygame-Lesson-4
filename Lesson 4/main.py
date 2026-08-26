import pygame
pygame.init()

screen = pygame.display.set_mode([500,500])

red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)
yellow=(255,255,0)
white=(255,255,255)
black=(0,0,0)

screen.fill(white)

position=(300,300)
radius=50
wid=2

pygame.draw.circle(screen,red,position,radius,wid)
pygame.display.update()

class myCircle():

    def __init__(self,color,pos,rad,wid=0):
        self.color = color
        self.pos = pos
        self.rad = rad
        self.wid = wid
        self.screen = screen

    def draw(self):
        pygame.draw.circle(self.screen,self.color,self.pos,self.rad,self.wid)

    def grow(self,r):
        self.rad = self.rad+r
        pygame.draw.circle(self.screen,self.color,self.pos,self.rad,self.wid)

#objects
blueCircle=myCircle(blue,position,radius+90,4)
redCircle=myCircle(red,position,radius+120,7)
greenCircle=myCircle(green,position,radius+160,11)
yellowCircle=myCircle(yellow,position,radius+60,9)




while True:
    pygame.display.update()

    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            pygame.quit()

        if event.type==pygame.MOUSEBUTTONDOWN:
            blueCircle.draw()
            redCircle.draw()
            greenCircle.draw()
            yellowCircle.draw()

            pygame.display.update()

        if event.type==pygame.MOUSEBUTTONUP:
            blueCircle.grow(1)
            redCircle.grow(4)
            greenCircle.grow(13)
            yellowCircle.grow(7)

        if event.type==pygame.MOUSEMOTION:
            pos=pygame.mouse.get_pos()
            blackCircle=myCircle(black,pos,5)
            blackCircle.draw()