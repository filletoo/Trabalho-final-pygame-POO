import pygame
from configuracoes import Settings
from pygame.sprite import Sprite, Group
from butoes import Button

import random

class Powerup(Sprite):
    TIPOS = [
        "dano",
        "explosao",
        "invencibilidade",
        "aumento_tiro",
        "velocidade_tiro",
        "vida_extra",
    ]

    def __init__(
        self,
        screen: pygame.Surface,
        configs: Settings,
        nuvem,
        tipo: str | None = None,
    ):
        super().__init__()
        self.screen = screen
        self.configs = configs
        self.tipo = tipo if tipo in self.TIPOS else random.choice(self.TIPOS)

        caminho = f"images/powerup_{self.tipo}.png"
        self.image = pygame.image.load(caminho).convert_alpha()
        self.image = pygame.transform.scale(self.image, self.configs.tam_powerup)
        self.rect = self.image.get_rect(center=nuvem.rect.center)
        self.speed = self.configs.powerup_spd
        self.son = pygame.mixer.Sound("sounds/powerup.wav")


    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom > self.screen.get_height():
            self.kill()

    def draw(self):
        self.screen.blit(self.image, self.rect)

    def aplicar(self, player, naves, balas_inimigas, explosoes):
        self.son.play()
        acoes = {
            "dano": lambda: self.aumentar_dano(player),
            "explosao": lambda: self.explosao(player, naves, balas_inimigas, explosoes),
            "invencibilidade": lambda: self.invencibilidade(player),
            "aumento_tiro": lambda: self.aumento_tiro(player),
            "velocidade_tiro": lambda: self.aumentar_velocidade_tiros(player),
            "vida_extra": lambda: self.vida_extra(player),
        }
        acoes[self.tipo]()

    def aumentar_dano(self, player):
        player.dano += 1
        player.fim_dano = pygame.time.get_ticks() + self.configs.duracao_powerup


    def explosao(self, player, naves, balas_inimigas, explosoes):
        for nave in list(naves):
            exp = Explosao(self.screen, self.configs, nave.rect.x, nave.rect.top)
            explosoes.add(exp)
            exp.son.play()
            nave.kill()
            player.pontos += 1
            if player.pontos % 10 == 0 and player.pontos != 0:
                player.nivel += 1
                self.configs.n += 1
                self.configs.m += 1

        for bala in list(balas_inimigas):
            bala.kill()


    def invencibilidade(self, player):
        player.set_invencivel(True)


    def aumento_tiro(self, player):
        player.nivel_tiro = min(3, player.nivel_tiro + 1)
        player.fim_aumento_tiro = pygame.time.get_ticks() + self.configs.duracao_powerup

    def aumentar_velocidade_tiros(self, player):
        player.velocidade_tiro += 3
        player.cooldown_tiro = max(100, player.cooldown_tiro - 35)
        player.fim_velocidade_tiro = pygame.time.get_ticks() + self.configs.duracao_powerup

    def vida_extra(self, player):
        player.vida += 1

class Nivel(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings):
    super(Nivel, self).__init__()
    self.screen = screen
    self.configs = configs   

    self.image = pygame.image.load('images/nivel.png')
    self.image = pygame.transform.scale(self.image,  self.configs.tam_nivel)
    self.rect = self.image.get_rect(midtop=(self.configs.screen_width // 2, 12))

    self.fonte_nivel = pygame.font.SysFont("arial", 20, bold=True)

  def exibir_nivel(self, nivel: int):
     self.screen.blit(self.image, self.rect)
     texto = self.fonte_nivel.render(f'NiVEL {nivel}', True, self.configs.azul_marinho)
     texto_rect = texto.get_rect(center=(self.rect.centerx + 16, self.rect.centery))
     self.screen.blit(texto, texto_rect)

class Menu(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings):
    super(Menu, self).__init__()
    self.screen = screen
    self.configs = configs

    #self.image = configs.image_menu.copy()
    #self.image = pygame.transform.scale(self.image, configs.tam_menu)
    #self.rect = self.image.get_rect()
    self.son_de_fundo = pygame.mixer.Sound("sounds/trilha_fundo.wav")
    self.son_de_fundo.set_volume(0.25)
    self.prep_botoes()

  def exibir_menu(self):
    #self.image.blit(self.image, self.rect)
    self.botoes.draw(self.screen)
    
  def prep_botoes(self):
        self.botoes = Group()
        botao_jogar = Button(self.configs, self.screen, 
                             "images/jogar.png", "botao_jogar", -(self.configs.tam_botao[1]//2 + 10))
        botao_sair = Button(self.configs, self.screen, 
                            "images/sair.png", "botao_sair", self.configs.tam_botao[1]//2 + 10)

        self.botoes.add(botao_jogar, botao_sair)


class Pontos(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings):
    super(Pontos, self).__init__()
    self.screen = screen
    self.configs = configs

    self.image = pygame.image.load('images/pontos.png').convert()
    self.image.set_colorkey((0, 0, 0))
    self.image = pygame.transform.scale(self.image,  self.configs.tam_pontos)
    self.rect = self.image.get_rect()

    self.rect.topright = (725, 23)
    self.fonte_vida = pygame.font.SysFont("arial", 25, bold=True)

  def exibir_pontos(self, ponto: int):
      qn_ponto = self.fonte_vida.render(f"x {ponto}", True, self.configs.vermelho)

      texto_rect = qn_ponto.get_rect()
      texto_rect.midleft = (self.rect.right + 8, self.rect.centery - 4)

      self.screen.blit(self.image, self.rect)
      self.screen.blit(qn_ponto, texto_rect)

class Vida(Sprite):
    def __init__(self, screen: pygame.Surface, configs: Settings):
        super(Sprite, self).__init__()
        self.screen = screen
        self.configs = configs

        self.image = pygame.image.load('images/vida.png')
        self.image = pygame.transform.scale(self.image,  self.configs.tam_vida)
        self.rect = self.image.get_rect()

        #seta a posição inicial
        self.rect.topleft = (15,15)
        self.fonte_vida = pygame.font.SysFont("arial", 25, bold=True)
        
    def exibir_vida(self, vida: int):
        qn_vida = self.fonte_vida.render(f"x {vida}", True, self.configs.vermelho)

        texto_rect = qn_vida.get_rect()
        texto_rect.midleft = (self.rect.right + 8, self.rect.centery)

        self.screen.blit(self.image, self.rect)
        self.screen.blit(qn_vida, texto_rect)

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

class Fundo(Sprite):
   def __init__(self, screen: pygame.Surface, configs: Settings, posx):
       super(Fundo, self).__init__()
       self.screen = screen
       self.screen_rect = screen.get_rect()
       self.configs = configs
       self.speed = configs.fundo_spd
       self.image = pygame.image.load("images/fundo.jpg")
       self.image = pygame.transform.scale(self.image, (configs.screen_width, configs.screen_height))
       self.rect = self.image.get_rect()
       self.rect.x = posx
       
   def update(self):
      if self.rect.right <= 0:
         self.rect.left = self.configs.screen_width
      else:
         self.rect.x += self.speed
