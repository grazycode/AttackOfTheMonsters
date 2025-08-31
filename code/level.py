#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame
import random
from code.player import Player
from code.monster import Monster


class Level:
    def __init__(self, window, number):
        self.window = window
        self.number = number
        self.player = Player((288, 280))  # starting position of the player
        self.monsters = pygame.sprite.Group()
        self.all_sprites = pygame.sprite.Group(self.player)

        for i in range(5 * number):  # more monsters as level increases
            x = random.randint(20, 550)
            y = random.randint(-200, -40)
            monster = Monster((x, y))
            self.monsters.add(monster)
            self.all_sprites.add(monster)

    def run(self):
        clock = pygame.time.Clock()
        running = True

        while running:
            keys = pygame.key.get_pressed()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "exit"
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        bullet = self.player.attack()
                        self.all_sprites.add(bullet)


            self.player.update(keys)
            self.monsters.update()

            # collision: bullet his monster
            for bullet in self.player.bullets:
                hits = pygame.sprite.spritecollide(bullet, self.monsters, True)
                if hits:
                    bullet.kill()
                    self.player.score += 10 * len(hits)

            # collision: monster his player
            hits = pygame.sprite.spritecollide(self.player, self.monsters, True)
            if hits:
                self.player.takeDamage(20 * len(hits))  # cada monstro tira 20 de HP
                if self.player.health <= 0:
                    return "gameover"


            if len(self.monsters) == 0:
                return "next"


            self.window.fill((0, 0, 0))
            self.all_sprites.draw(self.window)

            # HUD (score e vida)
            font = pygame.font.SysFont("Arial", 20)
            score_text = font.render(f"Score: {self.player.score}", True, (255, 255, 255))
            hp_text = font.render(f"HP: {self.player.health}", True, (255, 0, 0))
            self.window.blit(score_text, (10, 10))
            self.window.blit(hp_text, (10, 30))

            pygame.display.flip()
            clock.tick(60)