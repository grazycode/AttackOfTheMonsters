import pygame
import random
from code.Const import WIN_WIDTH, WIN_HEIGTH, COLOR_WHITE
from code.player import Player
from code.monster import Monster

class Level1:
    MONSTER_IMAGE = './asset/4Monster_Attack_000.png'
    BACKGROUND = './asset/game_background_1.png'  # Load background
    TOTAL_SCORE = 60

    def __init__(self, window):
        self.window = window
        self.clock = pygame.time.Clock()
        self.player = Player()
        self.all_sprites = pygame.sprite.Group(self.player)
        self.monsters = pygame.sprite.Group()
        self.score = 0
        self.spawn_monsters()
        self.bg = pygame.image.load(self.BACKGROUND).convert()
        self.bg = pygame.transform.scale(self.bg, (WIN_WIDTH, WIN_HEIGTH))

    def spawn_monsters(self):            # Spawn monsters far from player
        start_x = WIN_WIDTH + 50
        spacing = 150
        self.monsters.empty()
        for i in range(60):
            x = start_x + i * spacing
            y = random.randint(50, WIN_HEIGTH - 50)
            monster = Monster(x, y, self.MONSTER_IMAGE, speed=1.5)
            self.monsters.add(monster)
            self.all_sprites.add(monster)

    def run(self):
        running = True
        while running:
            self.clock.tick(60)
            keys = pygame.key.get_pressed()


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    bullet = self.player.attack()
                    if bullet:
                        self.all_sprites.add(bullet)

            # Player movement
            if keys[pygame.K_LEFT]:
                self.player.rect.x -= 5
            if keys[pygame.K_RIGHT]:
                self.player.rect.x += 5
            if keys[pygame.K_UP]:
                self.player.rect.y -= 5
            if keys[pygame.K_DOWN]:
                self.player.rect.y += 5

            self.player.update()


            for monster in self.monsters:
                bullet = monster.update()
                if bullet:
                    self.all_sprites.add(bullet)

            # Collision: bullet of player x monstros
            for bullet in self.player.bullets:
                hits = [m for m in self.monsters if m.rect.colliderect(bullet.rect)]
                for monster in hits:
                    monster.takeDamage(25)
                    bullet.kill()
                    if monster.health <= 0:
                        self.monsters.remove(monster)
                        self.all_sprites.remove(monster)
                        self.score += 10

            # bullets monstros x player
            for monster in self.monsters:
                for bullet in monster.bullets:
                    if self.player.rect.colliderect(bullet.rect):
                        self.player.takeDamage(10)
                        bullet.kill()


            hits = [m for m in self.monsters if m.rect.colliderect(self.player.rect)]
            for monster in hits:
                self.player.takeDamage(10)
                self.monsters.remove(monster)
                self.all_sprites.remove(monster)


            self.window.blit(self.bg, (0, 0))
            for sprite in self.all_sprites:
                self.window.blit(sprite.surf, sprite.rect)
            for bullet in self.player.bullets:
                self.window.blit(bullet.surf, bullet.rect)

            # HUD
            font = pygame.font.SysFont("Arial", 20)
            score_text = font.render(f"Score: {self.score}/{self.TOTAL_SCORE}", True, COLOR_WHITE)
            hp_text = font.render(f"HP: {self.player.health}", True, (255, 0, 0))
            back_text = font.render("Press M to Menu", True, COLOR_WHITE)

            self.window.blit(score_text, (10, 10))
            self.window.blit(hp_text, (10, 30))
            self.window.blit(back_text, (WIN_WIDTH - 150, 10))

            pygame.display.flip()

            # Back to menu
            if keys[pygame.K_m]:
                return "menu"

            # Reset level if player dies
            if self.player.health <= 0:
                return "restart"

            # Go Level2
            if self.score >= self.TOTAL_SCORE:
                return "next"

