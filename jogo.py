import random
from configuracoes import Settings
from game_functions import *
from inimigos import NaveInimiga, Nuvem
from player import Aviao
import pygame
from pygame.sprite import Group
from tiros import TiroInimigo, TiroPlayer
from pensa_num_nome import Menu, Pontos, Vida, Explosao, Nivel, Powerup, Fundo

class Jogo:
  def __init__(self):
    pygame.init()
    self.configs = Settings()
    self.tela = pygame.display.set_mode(
        (self.configs.screen_width, self.configs.screen_height)
    )

    self.configs.inicializar_imagens()
    self.fonte = pygame.font.SysFont("arial", 48, bold=True)
    self.fonte_ins = pygame.font.SysFont("arial", 25, bold=True)
    self.texto = self.fonte.render("Game Over!", True, self.configs.vermelho)
    self.instrucao = self.fonte_ins.render(
        "Pressione [R] para Jogar Novamente ou [ESC] para Sair",
        True,
        self.configs.dorado,
    )
  
    self.fundos = Group()
    self.fundos.add(Fundo(self.tela, self.configs, 0))
    self.fundos.add(Fundo(self.tela, self.configs, self.configs.screen_width))

    #self.son_de_fundo = pygame.mixer.Sound("sounds/trilha_fundo.wav")
    #self.son_de_fundo.set_volume(0.10)
    self.tocar_game_over = True
    self.son_game_over = pygame.mixer.Sound("sounds/game_over.wav")

    self.vida = Vida(self.tela, self.configs)
    self.pontos = Pontos(self.tela, self.configs)
    self.menu = Menu(self.tela, self.configs)
    self.nivel = Nivel(self.tela, self.configs)
    self.pontuacao = self.fonte_ins.render( f"TOTAL DE PONTOS: {self.pontos} NIVEL MAXIMO: {self.nivel}",True, self.configs.dorado,)

    self.clk = pygame.Clock()
    self.quit = False
    self.ultimo_spawn_nave = 0
    self.ultimo_spawn_nuvem = 0
    self.resetar()

  def resetar(self):
    self.configs = Settings()
    self.configs.inicializar_imagens()
    self.player = Aviao(self.tela, self.configs)
    self.naves: Group[NaveInimiga] = Group()
    self.balas_inimigas: Group[TiroInimigo] = Group()
    self.balas_player: Group[TiroPlayer] = Group()
    self.nuvens: Group[Nuvem] = Group()
    self.explosoes: Group[Explosao] = Group()
    self.powerups: Group[Powerup] = Group()
    self.ultimo_tiro_naves = 0
    self.tocar_game_over = True
    self.ultimo_spawn_nave = 0
    self.ultimo_spawn_nuvem = 0

  def run_game(self):
    while not self.quit:
      self.fundos.draw(self.tela)

      for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
          self.quit = True
          break

        check_eventos(evento, self)

      if self.player.jogar is False :
          self.exibir_menu()

      else: 
        self.menu.son_de_fundo.stop()
        if self.player.vida > 0:
          self.fundos.update()   
          self.update_jogo()

        else:
          self.gameover()

      pygame.display.update()
      self.clk.tick(40)

  def update_jogo(self):
    time = pygame.time.get_ticks()

    self.ultimo_spawn_nave = spawn_nave_wave(self.tela, self.naves, self.ultimo_spawn_nave, self.configs)
    self.ultimo_spawn_nuvem = spawn_nuvem(self.tela, self.nuvens, self.ultimo_spawn_nuvem, self.configs)
      
    if (time - self.ultimo_tiro_naves) >= self.configs.cooldown_tiro_naves:
      for nave in self.naves:
        nave.atirar(self.balas_inimigas)

      self.ultimo_tiro_naves = time

    for nuvem in self.nuvens:
      nuvem.jogar_powerup(self.powerups)

    self.player.atirar(self.balas_player)

    check_colisoes(
            self.tela, self.configs,
            self.player,
            self.naves,
            self.balas_player,
            self.balas_inimigas,
            self.powerups,
            self.explosoes,
        )

    self.player.update()
    self.balas_player.update()
    self.nuvens.update()
    self.naves.update()
    self.balas_inimigas.update()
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

  def exibir_menu(self):
    self.menu.exibir_menu()
    self.menu.son_de_fundo.play()

  def gameover(self):
    if self.tocar_game_over:
      self.son_game_over.play()
      self.tocar_game_over = False

    pontuacao = self.fonte_ins.render(
        f"TOTAL DE PONTOS: {self.player.pontos}  |  NÍVEL MÁXIMO: {self.player.nivel}",
        True,
        self.configs.dorado,
    )

    centro_x = self.configs.screen_width // 2
    self.tela.blit(self.texto, self.texto.get_rect(center=(centro_x, 220)))
    self.tela.blit(pontuacao, pontuacao.get_rect(center=(centro_x, 275)))
    self.tela.blit(self.instrucao, self.instrucao.get_rect(center=(centro_x, 325)))

    if self.player.jogar_de_novo:
      self.resetar()
      self.player.jogar = True
