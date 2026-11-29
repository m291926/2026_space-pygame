import pygame

class Enemymissile:
    def __init__(self, x, y):
        #initialize the variables and make the missiles
        self.image = pygame.Surface((13,54), pygame.SRCALPHA)
        self.area = (843,62,13,54)
        self.spritesheet = pygame.image.load(r'kenney_space-shooter-remastered/Spritesheet/sheet.png')
        self.image.blit(self.spritesheet, (0,0), self.area)
        self.image = pygame.transform.rotozoom(self.image, 180, 1/2)
        
        #make them travel at a fixed speed
        self.speed = 3
        #float the positions if the missiles are at a decimal position
        self.x = float(x)
        self.y = float(y)
        
        #get the center
        self.rect = self.image.get_rect(center = (self.x, self.y))

    def update(self):
        #make the missiles travel down
        self.y += self.speed
        self.rect.center = (self.x,self.y)
        
    def draw(self,screen):
        screen.blit(self.image, self.rect)