import pygame
from pygame.sprite import Sprite, Group
from configuracoes import Settings
from tiros import TiroInimigo
import math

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
        self.image = pygame.image.load("images/nave.png")
        self.image = pygame.transform.scale(self.image, configs.tam_nave)
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
    

        #posicao inicial
        self.rect.x = posx
        self.rect.y = posy

    def draw(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        self.rect.x += self.speed
        if self.rect.right < 0:
            self.kill() #para eles nao atirar de fora da tela 

    def atirar(self, balas: Group):
        if self.tipo == 'normal':
            bala = TiroInimigo(self.screen, self.configs, self)
            balas.add(bala)
            bala.son.play()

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

class Nuvem(Sprite):
    def __init__(self, screen, configs: Settings, posx, posy):
        super(Nuvem, self).__init__()
        self.screen = screen
        self.configs = configs

        #configuracoes
        self.dano = configs.nuvem_dano
        self.speed = configs.nuvem_spd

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
        self.rect.x += self.speed

    def jogar_raio(self, raios: Group):
        raio = Raio(self.screen, self.configs, self)

        raios.add(raio)

class Raio(Sprite):
    def __init__(self, screen, configs: Settings, dono):
        super(Raio, self).__init__()
        self.screen = screen
        self.configs = configs

        #configuracoes
        self.dano = dono.dano
        self.speed = dono.speed

        #imagem
        self.image = pygame.image.load("images/raio.png")
        self.image = pygame.transform.scale(self.image, (configs.tam_raio, self.image.height))
        self.rect = self.image.get_rect()
        
        self.screen_rect = screen.get_rect()
        #self.rect.height = self.screen_rect.h - self.rect.y

        #posicao inicial
        self.rect.centerx = dono.rect.centerx - 30
        self.rect.top = dono.rect.bottom 

    def update(self):
        self.rect.x += self.speed

    def draw(self):
        self.screen.blit(self.image, self.rect)


