import pygame
from pygame.sprite import Sprite, Group
from configuracoes import Settings
from tiros import TiroInimigo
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
        if tipo == 'normal':
            self.image_original = configs.imagem_nave_normal.copy()
        else:
            self.image_original = configs.imagem_nave_alt.copy()

        self.image_original = pygame.transform.scale(self.image_original, configs.tam_nave)
        self.image = self.image_original.copy()

        self.filtro_dano = pygame.Surface(self.image.get_size(), pygame.SRCALPHA)
        self.filtro_dano.fill((255, 90, 90, 255))

        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()
    
        #posicao inicial
        self.rect.x = posx
        self.rect.y = posy

        #flags
        self.danificado = False
        self.ultimo_dano = 0
        self.ultimo_tiro = pygame.time.get_ticks() - random.choice(range(0, configs.cooldown_tiro_naves, 100))

    def draw(self):   
        self.screen.blit(self.image, self.rect)
        
    def update(self):
        time = pygame.time.get_ticks()
        if self.danificado and (time - self.ultimo_dano) >= 200:
            self.danificado = False

        self.rect.x += self.speed
        if self.rect.right < 0:
            self.kill() #para eles nao atirar de fora da tela 

        elif self.danificado:
            self.image.blit(self.filtro_dano, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

        else:
            self.image = self.image_original.copy()

    def atirar(self, balas: Group):
        time = pygame.time.get_ticks()
        if (time - self.ultimo_tiro) >= self.configs.cooldown_tiro_naves:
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
            self.ultimo_tiro = time

    def danificar(self, dano):
        self.vida -= dano
        self.danificado = True
        self.ultimo_dano = pygame.time.get_ticks()

class Explosao(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings, posx, posy):
    super(Explosao, self).__init__()
    self.screen = screen
    self.screen_rect = screen.get_rect()
    self.configs = configs

    #imagem
    self.quant_frames = 5
    self.frames = []
    self.rects = []
    self.ultimo_frame = pygame.time.get_ticks()
    self.frame_atual = 0
    self.son = pygame.mixer.Sound("sounds/explosao.wav")

    for i in range(1, self.quant_frames + 1):
       frame = pygame.image.load(f"images/explosoes/explosao_{i}.png").convert_alpha()
       frame = pygame.transform.scale(frame, configs.tam_explosao)
       rect = frame.get_rect()
       rect.x, rect.y = posx, posy
       self.frames.append(frame)
       self.rects.append(rect)

    self.image = self.frames[0]
    self.rect = self.rects[0]

  def update(self):
     time = pygame.time.get_ticks()
     intervalo = self.configs.explosao_duracao / self.quant_frames
     if self.frame_atual > self.quant_frames - 2:
        self.kill()

     elif (time - self.ultimo_frame) >= intervalo:
        self.frame_atual += 1
        self.image = self.frames[self.frame_atual]
        self.rect = self.rects[self.frame_atual]
        self.ultimo_frame = time

  def draw(self):
     self.screen.blit(self.image, self.rect)
     #self.son.play()
