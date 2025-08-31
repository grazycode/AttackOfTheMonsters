import pygame

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        # Load and resize bullet image
        self.surf = pygame.image.load('./asset/ChargeArma.png').convert_alpha()
        self.surf = pygame.transform.scale(self.surf, (15, 15))
        self.rect = self.surf.get_rect(center=(x, y))
        self.speed = 8

    # Move bullet
    def update(self):
        self.rect.x += self.speed
        if self.rect.x > 600 or self.rect.x < -20:
            self.kill()


