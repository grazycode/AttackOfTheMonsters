#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from code.entity import Entity
from code.bullet import Bullet

class Monster(Entity):
    def __init__(self, x, y, image_path, speed=1.5):
        super().__init__("Monster", image_path, pos=(x, y), size=(50, 50), health=50)
        self.speed = speed
        self.pos_x = float(self.rect.x)
        self.bullets = pygame.sprite.Group()
        self.shoot_delay = 120
        self.shoot_counter = 0

    # Move left
    def move(self):
        self.pos_x -= self.speed
        self.rect.x = int(self.pos_x)

    def attack(self):
        self.shoot_counter += 1
        if self.shoot_counter >= self.shoot_delay:
            bullet = Bullet(self.rect.centerx - 25, self.rect.centery)
            bullet.speed = -6
            self.bullets.add(bullet)
            self.shoot_counter = 0
            return bullet
        return None

    def update(self):
        self.move()
        return self.attack()
