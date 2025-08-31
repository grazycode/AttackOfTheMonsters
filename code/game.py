#!/usr/bin/python
# -*- coding: utf-8 -*-
import pygame
from code.Const import WIN_WIDTH, WIN_HEIGTH
from code.menu import Menu
from code.level1 import Level1
from code.level2 import Level2
from code.level3 import Level3

HIGH_SCORE_FILE = "highscore.txt"


def load_high_score():
    try:
        with open(HIGH_SCORE_FILE, "r") as f:
            return int(f.read())
    except:
        return 0


def save_high_score(score):
    high_score = load_high_score()
    if score > high_score:
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(score))


class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGTH))
        pygame.display.set_caption("Attack of the Monsters")
        self.clock = pygame.time.Clock()

    def run(self):
        while True:
            # --- MENU ---
            menu = Menu(self.window)
            choice = menu.run()

            if choice == "START":
                total_score = 0  # pontuação acumulada

                # --- LEVEL 1 ---
                while True:
                    level1 = Level1(self.window)
                    result1 = level1.run()
                    total_score += level1.score

                    if result1 == "next":
                        # --- LEVEL 2 ---
                        while True:
                            level2 = Level2(self.window)
                            result2 = level2.run()
                            total_score += level2.score

                            if result2 == "win":
                                # --- LEVEL 3 ---
                                while True:
                                    level3 = Level3(self.window)
                                    result3 = level3.run()
                                    total_score += level3.score

                                    if result3 == "win":
                                        save_high_score(total_score)
                                        break
                                    elif result3 == "restart":
                                        total_score -= level3.score
                                        continue  # restart Level3
                                    elif result3 == "menu":
                                        save_high_score(total_score)
                                        break
                                break  # return to menu or continue after level 3
                            elif result2 == "restart":
                                total_score -= level2.score
                                continue  # reinicia Level2
                            elif result2 == "menu":
                                save_high_score(total_score)
                                break
                        break  # return to menu or continue after Level 1
                    elif result1 == "restart":
                        total_score -= level1.score
                        continue  # restart Level1
                    elif result1 == "menu":
                        save_high_score(total_score)
                        break

            elif choice == "CREDIT":
                # Uses the same background as the menu
                credit_background = pygame.image.load('./asset/orig_bigbackground.png').convert()
                credit_background = pygame.transform.scale(credit_background, (WIN_WIDTH, WIN_HEIGTH))
                self.window.blit(credit_background, (0, 0))

                font = pygame.font.SysFont("Arial", 25)
                text_lines = [
                    "RU: 4701446",
                    "ALUNA: GRAZYELLA DO NASCIMENTO LIMA",
                    "",
                    "Press M to return"
                ]

                for i, line in enumerate(text_lines):
                    text_surf = font.render(line, True, (255, 255, 255))
                    text_rect = text_surf.get_rect(center=(WIN_WIDTH // 2, 100 + i * 40))
                    self.window.blit(text_surf, text_rect)

                pygame.display.flip()

                waiting = True
                while waiting:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            quit()
                    keys = pygame.key.get_pressed()
                    if keys[pygame.K_m]:
                        waiting = False

            elif choice == "HIGH SCORE":
                bg_highscore = pygame.image.load('./asset/1.png').convert()
                bg_highscore = pygame.transform.scale(bg_highscore, (WIN_WIDTH, WIN_HEIGTH))
                self.window.blit(bg_highscore, (0, 0))

                font = pygame.font.SysFont("Arial", 30)
                high_score = load_high_score()


                text_surf = font.render(f"High Score: {high_score}", True, (255, 255, 255))
                text_rect = text_surf.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGTH // 2 - 20))
                self.window.blit(text_surf, text_rect)


                back_surf = font.render("Press M to return", True, (255, 255, 255))
                back_rect = back_surf.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGTH // 2 + 40))
                self.window.blit(back_surf, back_rect)

                pygame.display.flip()

                waiting = True
                while waiting:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            quit()
                    keys = pygame.key.get_pressed()
                    if keys[pygame.K_m]:
                        waiting = False

            elif choice == "EXIT":
                pygame.quit()
                quit()
