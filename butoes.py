import pygame
from pygame.sprite import Sprite

class Button(Sprite):
    def __init__(self, configs, screen, imagem, nome, posy, posx = 0):
        super(Button, self).__init__()

        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.configs = configs
      

        original = pygame.image.load(imagem).convert_alpha()
        largura = configs.largura_botao
        altura = round(original.get_height() * largura / original.get_width())
        self.image = pygame.transform.smoothscale(original, (largura, altura))

        self.rect = self.image.get_rect(center=self.screen_rect.center)
        self.rect.y += posy
        self.rect.x += posx
        # identificar o botão
        self.nome = nome

