import random
from configuracoes import Settings
from game_functions import check_colisoes, check_eventos
from inimigos import NaveInimiga, Nuvem, Raio
from player import Aviao
import pygame
from pygame.sprite import Group
from tiros import TiroInimigo, TiroPlayer

class Menu:
  def __init__(self, screen: pygame.Surface, configs: Settings):
    self.screen = screen
    self.configs = configs

    self.image = pygame.image.load('images/menu.jpg')
    self.image = pygame.transform.scale(self.image,  self.configs.tam_menu)
    self.rect = self.image.get_rect()

  def exibir_menu(self):
    self.screen.blit(self.image, self.rect)


class Pontos:
  def __init__(self, screen: pygame.Surface, configs: Settings):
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

class Vida:
    def __init__(self, screen: pygame.Surface, configs: Settings):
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

class Jogo:

  def __init__(self):
    pygame.init()
    self.configs = Settings()
    self.tela = pygame.display.set_mode(
        (self.configs.screen_width, self.configs.screen_height)
    )

    self.fonte = pygame.font.SysFont("arial", 48, bold=True)
    self.fonte_ins = pygame.font.SysFont("arial", 25, bold=True)
    self.texto = self.fonte.render("Game Over!", True, self.configs.vermelho)
    self.instrucao = self.fonte_ins.render(
        "Pressione [R] para Jogar Novamente ou [ESC] para Sair",
        True,
        self.configs.dorado,
    )

    self.image = pygame.image.load("images/fundo.jpg").convert()
    self.image = pygame.transform.scale(self.image, self.configs.tam_fum)
    self.rect = self.image.get_rect()

    self.vida = Vida(self.tela, self.configs)
    self.pontos = Pontos(self.tela, self.configs)
    self.menu = Menu(self.tela, self.configs)

    self.clk = pygame.Clock()
    self.quit = False
    self.resetar()

  def resetar(self):
    self.player = Aviao(self.tela, self.configs)
    self.naves: Group[NaveInimiga] = Group()
    self.balas_inimigas: Group[TiroInimigo] = Group()
    self.balas_player: Group[TiroPlayer] = Group()
    self.nuvens: Group[Nuvem] = Group()
    self.raios: Group[Raio] = Group()
    self.ticks = 0

  def run_game(self):

   
    while not self.quit: 
      
      self.tela.blit(self.image, self.rect)


      for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
          self.quit = True
          break

        if evento.type == pygame.KEYDOWN or evento.type == pygame.KEYUP:
          check_eventos(evento, self.player)

      if self.player.jogar is False :
          self.menu.exibir_menu()
      else:    

        if self.player.vida > 0:
          if self.ticks % 80 == 0:
            tipo = random.choice(["normal", "alt"])
            limite_y = self.tela.height - self.configs.tam_nave[1]
            y = random.randint(0, limite_y)
            nova_nave = NaveInimiga(
                self.tela, self.configs, tipo, self.tela.width, y
            )
            self.naves.add(nova_nave)

          if self.ticks % 70 == 0:
            for nave in self.naves:
              nave.atirar(self.balas_inimigas)

          self.player.mover()
          self.player.atirar(self.balas_player)
          self.balas_player.update()

          self.naves.update()
          self.balas_inimigas.update()
          self.nuvens.update()
          self.raios.update()

          check_colisoes(
              self.player,
              self.naves,
              self.balas_player,
              self.balas_inimigas,
              self.nuvens,
              self.raios,
          )

          self.player.draw()
          self.naves.draw(self.tela)
          self.balas_inimigas.draw(self.tela)
          self.nuvens.draw(self.tela)
          self.raios.draw(self.tela)
          self.balas_player.draw(self.tela)
          self.vida.exibir_vida(self.player.vida)
          self.pontos.exibir_pontos(self.player.pontos)


          self.ticks += 1
        else:
          self.tela.blit(self.texto, (270, 230))
          self.tela.blit(self.instrucao, (95, 300))

          if self.player.jogar_de_novo:
            self.resetar()
            self.player.jogar = True

      pygame.display.update()
      self.clk.tick(40)
