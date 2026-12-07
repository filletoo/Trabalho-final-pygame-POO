import pygame
from configuracoes import Settings
from pygame.sprite import Sprite, Group
from butoes import Button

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
