import pygame
from player import Aviao

def check_eventos(evento, player: Aviao):
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_d:
            player.moving_right = True
            player.moving_left = False

        if evento.key == pygame.K_a:
            player.moving_left = True
            player.moving_right = False

        if evento.key == pygame.K_w:
            player.moving_up = True
            player.moving_down = False
        
        if evento.key == pygame.K_s:
            player.moving_down = True
            player.moving_up = False

        if evento.key == pygame.K_SPACE:
            player.atirando = True

        if evento.key == pygame.K_q or evento.key == pygame.K_ESCAPE:
            pygame.quit()

    if evento.type == pygame.KEYUP:
        if evento.key == pygame.K_d:
            player.moving_right = False

        if evento.key == pygame.K_a:
            player.moving_left = False

        if evento.key == pygame.K_w:
            player.moving_up = False
        
        if evento.key == pygame.K_s:
            player.moving_down = False

        if evento.key == pygame.K_SPACE:
            player.atirando = False