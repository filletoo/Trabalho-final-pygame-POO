import pygame
from pygame.sprite import Sprite
from configuracoes import Settings

class Tiro(Sprite):
  def __init__(self, screen: pygame.Surface, configs: Settings, dono):
    super().__init__()
    self.screen = screen
    self.configs = configs
    self.dano = dono.dano
    self.speed = 0.0
    self.speedx = 0.0
    self.speedy = 0.0

  def draw(self):
    self.screen.blit(self.image, self.rect)

  def update(self):
    self.rect.x += self.speedx
    self.rect.y += self.speedy


    if (
        self.rect.left > self.configs.screen_width
        or self.rect.right < 0
        or self.rect.top > self.configs.screen_height
        or self.rect.bottom < 0
    ):
      self.kill()


class TiroPlayer(Tiro):
  
  def __init__(self, screen: pygame.Surface, configs: Settings, player, speedy: float = 0.0):
    super().__init__(screen, configs, player)
    self.speed = player.velocidade_tiro
    self.speedx = self.speed
    self.speedy = speedy

    self.image = pygame.image.load("images/tiro.png").convert_alpha()
    self.image = pygame.transform.scale(self.image, configs.tam_tiro_player)
    self.son = pygame.mixer.Sound("sounds/tiro_player.wav")
    self.rect = self.image.get_rect()
    self.rect.midleft = player.rect.midright


    largura_hb = max(10, int(self.rect.width * 0.4))
    altura_hb = max(8, int(self.rect.height * 0.6))
    self.hitbox = pygame.Rect(0, 0, largura_hb, altura_hb)
    self.hitbox.midright = self.rect.midright

  def update(self):
    super().update()
    #self.son.play()
    self.hitbox.midright = self.rect.midright


class TiroInimigo(Tiro):

  def __init__(self, screen: pygame.Surface, configs: Settings, inimigo):
    super().__init__(screen, configs, inimigo)
    self.speed = inimigo.speed - configs.tiro_nave_spd
    self.speedx = self.speed
    self.speedy = 0

    self.image = pygame.image.load("images/bullet.png").convert_alpha()
    self.image = pygame.transform.scale(self.image, configs.tam_tiro_nave)
    
    self.son = pygame.mixer.Sound("sounds/tiro_inimigo.wav")
    self.rect = self.image.get_rect()
    self.rect.centery = inimigo.rect.centery
    self.rect.right = inimigo.rect.left

    self.hitbox = self.rect.copy()

  def update(self):
    super().update()
    #self.son.play()
    self.hitbox.center = self.rect.center

  def rotate(self, angulo):
    self.image = pygame.transform.rotate(self.image, angulo)
    self.rect = self.image.get_rect(x=self.rect.x, y=self.rect.y)
    self.hitbox = self.rect.copy()
    
