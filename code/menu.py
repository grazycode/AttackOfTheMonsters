#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from pygame import Surface, Rect
from pygame.font import Font
import os
from code.Const import WIN_WIDTH, MENU_OPTION, COLOR_WHITE

class Menu:
    def __init__(self, window):
        self.window = window
        try:
            bg_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'asset', 'orig_bigbackground.png')
            self.surf = pygame.image.load(bg_path).convert_alpha()
            self.rect = self.surf.get_rect(left=0, top=0)
        except Exception as e:
            print("Error loading menu background:", e)
            pygame.quit()
            quit()

        self.option_rects = []

    def run(self):
        try:
            music_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'asset', '820337__jjbbllkk__morphagene-ambient-mg-fantasy-03.wav')
            pygame.mixer_music.load(music_path)
            pygame.mixer_music.play(-1)
        except Exception as e:
            print("Erro ao carregar música do menu:", e)

        while True:
            self.window.blit(self.surf, self.rect)           # Draw title
            self.menu_text(50, "ATTACK OF THE", (80, 102, 179), ((WIN_WIDTH / 2), 70))
            self.menu_text(50, "MONSTERS", (80, 102, 179), ((WIN_WIDTH / 2), 120))

            self.option_rects.clear()                     # Draw menu options
            for i, option in enumerate(MENU_OPTION):
                rect = self.menu_text(20, option, COLOR_WHITE, ((WIN_WIDTH / 2), 180 + 30 * i))
                self.option_rects.append((option, rect))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    for option, rect in self.option_rects:
                        if rect.collidepoint(mouse_pos):
                            return option

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Showcard Gothic", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(text_surf, text_rect)
        return text_rect
