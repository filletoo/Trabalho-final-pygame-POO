import pygame
from pygame.sprite import Sprite

class Button(Sprite):
    def __init__(self, configs, screen, imagem, nome, posy):
        super(Button, self).__init__()

        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.configs = configs

        self.image = pygame.image.load(imagem)
        self.image = pygame.transform.scale(self.image, configs.tam_botao)
        self.rect = self.image.get_rect()

        self.rect.center = self.screen_rect.center
        self.rect.y += posy

        # identificar o botão
        self.nome = nome
