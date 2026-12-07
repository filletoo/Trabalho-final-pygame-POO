import pygame
from pygame.sprite import Sprite

class Button(Sprite):
    def __init__(self, configs, screen, imagem, nome, centro):
        super(Button, self).__init__()

        self.screen = screen
        self.configs = configs
        self.nome = nome

        original = pygame.image.load(imagem).convert_alpha()
        largura = round(screen.get_width() * configs.largura_botao)
        altura = round(original.get_height() * largura / original.get_width())
        self.image = pygame.transform.smoothscale(original, (largura, altura))

        self.rect = self.image.get_rect(center=centro)
