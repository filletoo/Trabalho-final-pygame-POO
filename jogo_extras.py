import pygame
from configuracoes import Settings
from pygame.sprite import Sprite, Group
from butoes import Button

class Menu(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings):
    super(Menu, self).__init__()
    self.screen = screen
    self.configs = configs

    self.image = self.configs.imagem_menu.copy()
    self.image = pygame.transform.scale(self.image, self.configs.tam_menu)
    self.rect = self.image.get_rect()
    self.son_de_fundo = pygame.mixer.Sound("sounds/trilha_fundo.wav")
    self.son_de_fundo.set_volume(0.25)
    self.prep_botoes()

  def exibir_menu(self):
    self.screen.blit(self.image, self.rect)
    self.botoes.draw(self.screen)
    
  def prep_botoes(self):
    self.botoes = Group()
    largura, altura = self.screen.get_size()

    cx = round(largura * self.configs.centro_botoes[0])
    cy = round(altura * self.configs.centro_botoes[1])
    dx = round(largura * self.configs.espaco_botoes)

    botao_jogar = Button(self.configs, self.screen, 
                          "images/menus_e_huds/jogar.png", "botao_jogar", (cx - dx, cy))
    botao_sair = Button(self.configs, self.screen, 
                        "images/menus_e_huds/sair.png", "botao_sair",(cx + dx, cy))

    self.botoes.add(botao_jogar, botao_sair)
    
class Nivel(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings):
    super(Nivel, self).__init__()
    self.screen = screen
    self.configs = configs   

    self.image = pygame.image.load('images/menus_e_huds/nivel.png')
    self.image = pygame.transform.scale(self.image,  self.configs.tam_nivel)
    self.rect = self.image.get_rect(midtop=(self.configs.screen_width // 2, 12))

    self.fonte_nivel = pygame.font.SysFont("arial", 20, bold=True)

  def exibir_nivel(self, nivel: int):
     self.screen.blit(self.image, self.rect)
     texto = self.fonte_nivel.render(f'NiVEL {nivel}', True, self.configs.azul_marinho)
     texto_rect = texto.get_rect(center=(self.rect.centerx + 16, self.rect.centery))
     self.screen.blit(texto, texto_rect)

class Pontos(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings):
    super(Pontos, self).__init__()
    self.screen = screen
    self.configs = configs

    self.image = pygame.image.load('images/menus_e_huds/pontos.png').convert()
    self.image.set_colorkey((0, 0, 0))
    self.image = pygame.transform.scale(self.image,  self.configs.tam_pontos)
    self.rect = self.image.get_rect()

    self.margem = 15  
    self.rect.top = 23
    self.fonte_vida = pygame.font.SysFont("arial", 25, bold=True)

  def exibir_pontos(self, ponto: int):
      qn_ponto = self.fonte_vida.render(f"x {ponto}", True, self.configs.vermelho)
      texto_rect = qn_ponto.get_rect()

      largura_total = self.rect.width + 8 + texto_rect.width
      self.rect.left = self.screen.get_width() - self.margem - largura_total
      texto_rect.midleft = (self.rect.right + 8, self.rect.centery - 4)

      self.screen.blit(self.image, self.rect)
      self.screen.blit(qn_ponto, texto_rect)

class Vida(Sprite):
    def __init__(self, screen: pygame.Surface, configs: Settings):
        super(Sprite, self).__init__()
        self.screen = screen
        self.configs = configs

        self.image = pygame.image.load('images/menus_e_huds/vida.png')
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
       self.configs = configs
       
       self.speed = configs.fundo_spd

       self.image = pygame.image.load("images/menus_e_huds/fundo.jpg")
       self.image = pygame.transform.scale(self.image, (configs.screen_width, configs.screen_height))
       self.rect = self.image.get_rect()
       self.rect.x = posx
       
   def update(self):
      if self.rect.right <= 0:
         self.rect.left = self.configs.screen_width
      else:
         self.rect.x += self.speed
