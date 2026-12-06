import pygame
from pygame.sprite import Sprite, Group
from configuracoes import Settings
from tiros import TiroInimigo
from pensa_num_nome import Powerup
import math
import random

class NaveInimiga(Sprite):
    def __init__(self, screen, configs: Settings, tipo, posx, posy):
        super(NaveInimiga, self).__init__()
        self.screen = screen
        self.configs = configs

        #'normal' ou 'alt'
        self.tipo = tipo

        #configuracoes
        self.vida = configs.nave_vida
        self.dano = configs.nave_dano
        self.speed = configs.nave_spd

        #imagem
        self.image = pygame.image.load("images/nave.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, configs.tam_nave)
        #self.imagem_original = self.image.copy()
        #self.filtro_dano = pygame.Surface(self.image.get_size(), pygame.SRCALPHA)
        #self.filtro_dano.fill((255, 90, 90, 255))
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
    
        #posicao inicial
        self.rect.x = posx
        self.rect.y = posy
        self.danificado = True

    def draw(self):
        if self.danificado:
            #self.image = self.imagem_original.copy()
            #self.image.blit(self.filtro_dano, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            self.screen.blit(self.image, self.rect)
        
    def update(self):
        self.rect.x += self.speed
        if self.rect.right < 0:
            self.kill() #para eles nao atirar de fora da tela 

    def atirar(self, balas: Group):
        if self.tipo == 'normal':
            bala = TiroInimigo(self.screen, self.configs, self)
            balas.add(bala)

        elif self.tipo == 'alt':
            angulo = self.configs.nave_angle
            ang_inicial = -(angulo // 2)
            ang_final = angulo // 2
            step = angulo // (self.configs.nave_tiros - 1)

            angulos = list(range(ang_inicial, ang_final + 1, step))
            for a in angulos:
                a_ = a*math.pi/180
                bala = TiroInimigo(self.screen, self.configs, self)
                bala.speedx = bala.speed*math.cos(a_)
                bala.speedy = bala.speed*math.sin(a_)
                bala.rotate(-a)
                balas.add(bala)
                
        bala.son.play()

    def danificar(self, dano):
        self.vida -= dano

class Nuvem(Sprite):
    TIPO_POWERUPS = [
                    "dano",
                    "explosao",
                    "invencibilidade",
                    "aumento_tiro",
                    "velocidade_tiro",
                    "vida_extra",
                ]
    
    def __init__(self, screen, configs: Settings, pos_powerup, posx, posy):
        super(Nuvem, self).__init__()
        self.screen = screen
        self.configs = configs

        #configuracoes
        self.dano = configs.nuvem_dano
        self.speed = configs.nuvem_spd
        self.pos_powerup = pos_powerup
        self.ja_jogou = False

        #imagem
        self.image = pygame.image.load("images/nuvem.png")
        self.image = pygame.transform.scale(self.image, configs.tam_nuvem)
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        #posicao inicial
        self.rect.x = posx
        self.rect.y = posy

    def draw(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        if self.rect.right < 0:
            self.kill() #para eles nao atirar de fora da tela 
        else:
            self.rect.x += self.speed

    def jogar_powerup(self, powerups: Group):
        if not self.ja_jogou and self.rect.centerx <= self.pos_powerup:
            tipo = random.choice(Nuvem.TIPO_POWERUPS)
            powerup = Powerup(self.screen, self.configs, self, tipo)
            powerups.add(powerup)
            self.ja_jogou = True
