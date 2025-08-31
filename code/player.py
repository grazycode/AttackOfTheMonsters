#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from code.entity import Entity
from code.bullet import Bullet


class Player(Entity):
    def __init__(self):
        super().__init__("Player", "./asset/IdlePlayer.png", pos=(100, 200), size=(50, 50), health=100)
        self.bullets = pygame.sprite.Group()

    # Shoot bullet
    def attack(self):
        bullet = Bullet(self.rect.centerx + 25, self.rect.centery)
        self.bullets.add(bullet)
        return bullet

    # Update bullets
    def update(self):
        self.bullets.update()
