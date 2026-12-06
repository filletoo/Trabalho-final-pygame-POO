import pygame
from pygame.sprite import Sprite, Group
from configuracoes import Settings
from tiros import TiroPlayer
from math import *
import random

class Aviao(Sprite):
    def __init__(self, screen: pygame.Surface, configs: Settings):
        super(Aviao, self).__init__()
        self.ultimo_tiro = 0
        self.cooldown_base = 250
        self.cooldown_tiro = self.cooldown_base
        self.inicio_inv = 0


        #powerups
        #self.fim_inv = 0
        self.fim_dano = 0
        self.fim_aumento_tiro = 0
        self.fim_velocidade_tiro = 0        

        self.screen = screen
        self.configs = configs

        self.image = pygame.image.load('images/aviao.png')
        self.image = pygame.transform.scale(self.image, configs.tam_player)
        self.son = pygame.mixer.Sound("sounds/dano.wav")
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()


        #seta a posição inicial
        self.rect.centery = screen.height//2
        self.rect.left = screen.width*0.10
   

        self.vida = configs.player_vida
        self.dano = configs.player_dano
        self.speed = configs.player_spd
        self.pontos = configs.pontos
        self.nivel = configs.nivel
        self.nivel_tiro = 1
        self.velocidade_tiro = configs.tiro_nave_spd

        #flags de movimento
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False
        self.atirando = False
        self.jogar_de_novo = False
        self.jogar = False
        self.invencivel = False
        self.visivel = True
        self.tempo_ultimo_pisca = 0

    def draw(self):
        if self.visivel:
            self.screen.blit(self.image, self.rect)

    def update(self):
        fator = 1
        diagonais = (self.moving_right and self.moving_up,
                     self.moving_up and self.moving_left,
                     self.moving_left and self.moving_down,
                     self.moving_down and self.moving_right)

        if any(diagonais): fator = sqrt(2)
        
        if self.moving_right and self.rect.right < self.screen.get_width():
            self.rect.x += self.speed/fator

        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.speed/fator

        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed/fator

        if self.moving_down and self.rect.bottom < self.screen.get_height():
            self.rect.y += self.speed/fator

        time = pygame.time.get_ticks()

        if (time - self.inicio_inv) >= self.configs.duracao_inv:
            self.set_invencivel(False)

        if self.fim_dano and time >= self.fim_dano:
            self.dano = self.configs.player_dano
            self.fim_dano = 0

        
        if self.fim_aumento_tiro and time >= self.fim_aumento_tiro:
            self.nivel_tiro = 1
            self.fim_aumento_tiro = 0

       
        if self.fim_velocidade_tiro and time >= self.fim_velocidade_tiro:
            self.velocidade_tiro = self.configs.tiro_player_spd
            self.cooldown_tiro = self.cooldown_base
            self.fim_velocidade_tiro = 0

        if self.invencivel and (time - self.tempo_ultimo_pisca) >= 200 :
            self.visivel = not self.visivel
            self.tempo_ultimo_pisca = time
        
    def atirar(self, balas: Group):
        time = pygame.time.get_ticks()
        if self.atirando and (time - self.ultimo_tiro >= self.cooldown_tiro):
            if self.nivel_tiro == 1:
                bala = TiroPlayer(self.screen, self.configs, self, speedy=0.0)
                balas.add(bala)
                bala.son.play()
            elif self.nivel_tiro == 2:
                b1 = TiroPlayer(self.screen, self.configs, self, speedy=-1.5)
                b2 = TiroPlayer(self.screen, self.configs, self, speedy=1.5)
                balas.add(b1, b2)
                b1.son.play()
            else:
                b1 = TiroPlayer(self.screen, self.configs, self, speedy=0.0)
                b2 = TiroPlayer(self.screen, self.configs, self, speedy=-2.5)
                b3 = TiroPlayer(self.screen, self.configs, self, speedy=2.5)
                balas.add(b1, b2, b3)
                b1.son.play()
            self.ultimo_tiro = time

    def danificar(self, dano):
        if not self.invencivel:
            self.vida -= dano
            self.set_invencivel(True)

    def set_invencivel(self, setar):
        self.invencivel = setar
        if setar:
            self.inicio_inv = pygame.time.get_ticks()
        else:
            self.visivel = True
