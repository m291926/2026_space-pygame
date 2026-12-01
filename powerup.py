import pygame

class Powerup:
    def __init__(self, x, y):
        #make the powerups
        self.image = pygame.Surface((34,33), pygame.SRCALPHA)
        self.area = (491,182,34,33)
        self.spritesheet = pygame.image.load(r'kenney_space-shooter-remastered\Spritesheet\sheet.png')
        self.image.blit(self.spritesheet, (0,0), self.area)
        
        self.x = x in range(34, 716, 34)
        self.y = 0
        
    def update(self,speed):
        #make the powerups travel at a constant speed downwards
        self.speed = speed
        self.y += self.speed
        
    def draw(self, screen):
        #get the center
        self.rect = self.image.get_rect(center = (self.x, self.y))
        screen.blit(self.image, self.rect)