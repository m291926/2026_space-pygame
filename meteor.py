import pygame



class Meteor:
    def __init__(self, x, y):
        #make the meteors
        self.image = pygame.Surface((43,43), pygame.SRCALPHA)
        self.area = (674,219,43,43)
        self.spritesheet = pygame.image.load(r'kenney_space-shooter-remastered\Spritesheet\sheet.png')
        self.image.blit(self.spritesheet, (0,0), self.area)
        
        self.x = x
        self.y = 0
        
        #get the center
        self.rect = self.image.get_rect(center = (self.x, self.y))
        
    def update(self,speed):
        #make the meteors travel at a constant speed downwards
        self.speed = speed
        self.y += self.speed
        self.rect.center = (self.x, self.y)
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)