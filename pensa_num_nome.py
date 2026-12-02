import pygame
from configuracoes import Settings
from pygame.sprite import Sprite

class Menu(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings):
    super(Menu, self).__init__()
    self.screen = screen
    self.configs = configs

    self.image = pygame.image.load('images/menu.jpg')
    self.image = pygame.transform.scale(self.image,  self.configs.tam_menu)
    self.rect = self.image.get_rect()

  def exibir_menu(self):
    self.screen.blit(self.image, self.rect)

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