import pygame
from configuracoes import Settings
from pygame.sprite import Sprite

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

    self.son_de_fundo = pygame.mixer.Sound("sounds/trilha_fundo.wav")
    self.son_de_fundo.set_volume(0.25)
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
       self.frames.append(frame)
       self.rects.append(frame.get_rect())

    self.image = self.frames[0]
    self.rect = self.image.get_rect()

    #posicao inicial
    self.rect.x = posx
    self.rect.y = posy

  def update(self):
     time = pygame.time.get_ticks()
     intervalo = self.configs.explosao_duracao / self.quant_frames
     if self.frame_atual > self.quant_frames - 1:
        self.kill()

     elif (time - self.ultimo_frame) >= intervalo:
        self.image = self.frames[self.frame_atual]
        self.frame_atual += 1
        posx, posy = self.rect.x, self.rect.y
        self.rect = self.image.get_rect()
        self.rect.x, self.rect.y = posx, posy
        self.ultimo_frame = time

  def draw(self):
     self.screen.blit(self.image, self.rect)
     #self.son.play()
