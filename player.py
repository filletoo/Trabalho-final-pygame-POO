import pygame
from pygame.sprite import Sprite, Group
from configuracoes import Settings
from inimigos import Bullet
from math import *
import random

class Aviao(Sprite):
    def __init__(self, screen: pygame.Surface, configs: Settings):
        super(Aviao, self).__init__()

        self.screen = screen
        self.configs = configs

        self.image = pygame.image.load('images/aviao.png')
        self.image = pygame.transform.scale(self.image, configs.tam_player)
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        #seta a posição inicial
        self.rect.centery = screen.height//2
        self.rect.left = screen.width*0.10

        self.vida = configs.player_vida
        self.dano = configs.player_dano
        self.speed = configs.player_spd

        #flags de movimento
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False
        self.atirando = False

    def draw(self):
        self.screen.blit(self.image, self.rect)

    def mover(self):
        if self.moving_right and self.rect.right < self.screen.get_width():
            self.rect.x += self.speed

        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.speed

        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed

        if self.moving_down and self.rect.bottom < self.screen.get_height():
            self.rect.y += self.speed

    def check_colisao(self, obj):
        if self.rect.colliderect(obj):
           return True

        return False

    def atirar(self, balas: Group):
        if self.atirando:
            bala = Bullet(self.screen, self.configs, self)
            balas.add(bala)