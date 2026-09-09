import pygame
pygame.init()

screen = pygame.display.set_mode([800,800])

red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)
yellow=(255,255,0)
white=(255,255,255)
black=(0,0,0)

screen.fill(white)

pygame.display.update()

class Rect():

    def __init__(self, color, pos, size, width=0):
        self.color=color
        self.pos=pos
        self.size=size
        self.width=width
        self.screen=screen

    def draw(self):
        self.rect_draw=pygame.draw.rect(self.screen, self.color,(*self.pos, *self.size), self.width)

    def grow(self,d):
        self.size=(self.size[0]+d, self.size[1]+d)

#objects
blueRect=Rect(blue,(300,300),(90,90))
redRect=Rect(red,(300,300),(120,120))
greenRect=Rect(green,(300,300),(160,160))
yellowRect=Rect(yellow,(300,300),(60,60))

while True:
    pygame.display.update()

    for event in pygame.event.get():

        pygame.display.update()

        if event.type==pygame.QUIT:
            pygame.quit()

            pygame.display.update()

        if event.type==pygame.MOUSEBUTTONDOWN:
            blueRect.draw()
            redRect.draw()
            greenRect.draw()
            yellowRect.draw()

            pygame.display.update()

        if event.type==pygame.MOUSEBUTTONUP:
            blueRect.grow(10)
            redRect.grow(40)
            greenRect.grow(130)
            yellowRect.grow(70)

            pygame.display.update()