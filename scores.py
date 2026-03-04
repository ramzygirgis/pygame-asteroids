import pygame
from constants import SCORE_POSITION_X, SCORE_POSITION_Y, SCREEN_WIDTH, SCREEN_HEIGHT

def show_score(screen, score):
    pygame.font.init()
    font = pygame.font.Font('freesansbold.ttf', 32)

    score_text_surface = font.render("Score: " + str(score), True, (255, 255, 255)) # White color
    screen.blit(score_text_surface, (SCORE_POSITION_X, SCORE_POSITION_Y))

def end_screen(screen, score):
    pygame.font.init()
    font = pygame.font.Font('freesansbold.ttf', 32)

    score_text_surface = font.render("Game over! Score: " + str(score), True, (255, 255, 255)) # White color
    screen.blit(score_text_surface, (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)) 