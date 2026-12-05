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
        self.image = pygame.image.load("images/nave.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, configs.tam_nave)
        self.imagem_original = self.image.copy()
        self.filtro_dano = pygame.Surface(self.image.get_size(), pygame.SRCALPHA)
        self.filtro_dano.fill((255, 90, 90, 255))
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
    
        #posicao inicial
        self.rect.x = posx
        self.rect.y = posy
        self.danificado = True

    def draw(self):
        if self.danificado:
            self.image = self.imagem_original.copy()
            self.image.blit(self.filtro_dano, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            self.screen.blit(self.image, self.rect)
        else:
            self.screen.blit(self.imagem_original, self.rect)
        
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
    def __init__(self, screen, configs: Settings, cooldown_raio, posx, posy):
        super(Nuvem, self).__init__()
        self.screen = screen
        self.configs = configs

        #configuracoes
        self.dano = configs.nuvem_dano
        self.speed = configs.nuvem_spd
        self.cooldown_raio = cooldown_raio
        self.ultimo_raio = pygame.time.get_ticks()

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

    def jogar_raio(self, raios: Group):
        time = pygame.time.get_ticks()
        if (time - self.ultimo_raio) >= self.cooldown_raio:
            raio = Raio(self.screen, self.configs, self)
            raios.add(raio)
            self.ultimo_raio = time

class Raio(Sprite):
    def __init__(self, screen, configs: Settings, dono):
        super(Raio, self).__init__()
        self.screen = screen
        self.configs = configs

        #configuracoes
        self.dano = dono.dano
        self.speed = dono.speed
        self.duracao = configs.duracao_raio
        self.criacao = pygame.time.get_ticks()

        #imagem
        self.image = pygame.image.load("images/raio.png")
        self.image = pygame.transform.scale(self.image, (configs.tam_raio, configs.screen_height))
        self.rect = self.image.get_rect()
        
        self.screen_rect = screen.get_rect()
        #self.rect.height = self.screen_rect.h - self.rect.y

        #posicao inicial
        self.rect.centerx = dono.rect.centerx - 30
        self.rect.top = dono.rect.bottom 

    def update(self):
        if self.rect.right < 0:
            self.kill() #para eles nao atirar de fora da tela 
        else:
            time = pygame.time.get_ticks()
            if (time - self.criacao) >= self.duracao:
                self.kill()

            else:
                self.rect.x += self.speed

    def draw(self):
        self.screen.blit(self.image, self.rect)


