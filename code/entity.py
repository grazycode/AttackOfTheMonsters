#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame


# Base class for all entities
class Entity(pygame.sprite.Sprite):
    def __init__(self, name, image_path, pos, size=(40, 40), health=100):
        super().__init__()
        self.name = name

        # Load and resize image
        self.surf = pygame.image.load(image_path).convert_alpha()
        self.surf = pygame.transform.scale(self.surf, size)
        self.rect = self.surf.get_rect(center=pos)
        self.health = health

    def move(self):
        pass

    def attack(self):
        pass

    # Take damage
    def takeDamage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.kill()  # Remove entity
