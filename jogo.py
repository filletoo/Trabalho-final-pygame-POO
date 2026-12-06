import random
from configuracoes import Settings
from game_functions import *
from inimigos import NaveInimiga, Nuvem
from player import Aviao
import pygame
from pygame.sprite import Group
from tiros import TiroInimigo, TiroPlayer
from pensa_num_nome import Menu, Pontos, Vida, Explosao, Nivel, Powerup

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

    #self.son_de_fundo = pygame.mixer.Sound("sounds/trilha_fundo.wav")
    #self.son_de_fundo.set_volume(0.10)
    self.tocar_game_over = True
    self.son_game_over = pygame.mixer.Sound("sounds/game_over.wav")
    self.image = pygame.image.load("images/fundo.jpg").convert()
    self.image = pygame.transform.scale(self.image, self.configs.tam_fum)
    self.rect = self.image.get_rect()

    self.vida = Vida(self.tela, self.configs)
    self.pontos = Pontos(self.tela, self.configs)
    self.menu = Menu(self.tela, self.configs)
    self.nivel = Nivel(self.tela, self.configs)

    self.clk = pygame.Clock()
    self.quit = False
    self.ultimo_spawn_nave = 0
    self.ultimo_spawn_nuvem = 0
    self.resetar()

  def resetar(self):
    self.player = Aviao(self.tela, self.configs)
    self.naves: Group[NaveInimiga] = Group()
    self.balas_inimigas: Group[TiroInimigo] = Group()
    self.balas_player: Group[TiroPlayer] = Group()
    self.nuvens: Group[Nuvem] = Group()
    self.explosoes: Group[Explosao] = Group()
    self.powerups: Group[Powerup] = Group()
    self.ticks = 0
    self.tocar_game_over = True
    self.ultimo_spawn = 0
    self.configs = Settings()

  def run_game(self):
    while not self.quit: 
      self.tela.blit(self.image, self.rect)

      for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
          self.quit = True
          break

        check_eventos(evento, self.player)

      if self.player.jogar is False :
          self.menu.exibir_menu()
          self.menu.son_de_fundo.play()
      else:    
        self.menu.son_de_fundo.stop()
        if self.player.vida > 0:
          self.ultimo_spawn_nave = spawn_nave_wave(self.tela, self.naves, self.ultimo_spawn_nave, self.configs)
          self.ultimo_spawn_nuvem = spawn_nuvem(self.tela, self.nuvens, self.ultimo_spawn_nuvem, self.configs)
            
          if self.ticks % 70 == 0:
            for nave in self.naves:
              nave.atirar(self.balas_inimigas)
              print(self.configs.tam_tiro_player)

          self.nuvens.update()
          for nuvem in self.nuvens:
            nuvem.jogar_powerup(self.powerups)

          self.player.update()
          self.player.atirar(self.balas_player)
          self.balas_player.update()

          self.naves.update()
          self.balas_inimigas.update()
          

          check_colisoes(
              self.tela, self.configs,
              self.player,
              self.naves,
              self.balas_player,
              self.balas_inimigas,
              self.powerups,
              self.explosoes
          )
          self.powerups.update()
          self.explosoes.update()
          self.explosoes.draw(self.tela)
          self.player.draw()
          self.powerups.draw(self.tela)
          self.naves.draw(self.tela)
          self.balas_inimigas.draw(self.tela)
          self.nuvens.draw(self.tela)
          self.balas_player.draw(self.tela)
          self.vida.exibir_vida(self.player.vida)
          self.pontos.exibir_pontos(self.player.pontos)
          self.nivel.exibir_nivel(self.player.nivel)
          #self.son_de_fundo.play()

          self.ticks += 1
        else:
          if self.tocar_game_over:
            self.son_game_over.play()
            self.tocar_game_over = False

          self.tela.blit(self.texto, (270, 230))
          self.tela.blit(self.instrucao, (95, 300))

          if self.player.jogar_de_novo:
            self.resetar()
            self.player.jogar = True

      pygame.display.update()
      self.clk.tick(40)
