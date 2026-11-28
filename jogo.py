import pygame
from pygame.sprite import Group
from configuracoes import Settings
from inimigos import NaveInimiga, Nuvem, Raio, Bullet
from player import Aviao
from game_functions import *
import random

def run_game():
    pygame.init()
    configs = Settings()
    tela = pygame.display.set_mode((configs.screen_width, configs.screen_height))

    player = Aviao(tela, configs)
    naves: Group[NaveInimiga] = Group()
    balas_inimigas: Group[Bullet] = Group()
    balas_player: Group[Bullet] = Group()
    nuvens: Group[Nuvem] = Group()
    raios: Group[Raio] = Group()

    ticks = 0
    clk = pygame.Clock()
    quit = False

    while not quit:
        tela.fill('green')
    
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                quit = True
                break
    
            if evento.type == pygame.KEYDOWN or evento.type == pygame.KEYUP:
                check_eventos(evento, player)
    
        #spawnar tarefa a cada tantos segundos
        if ticks % 80 == 0:
            tipo = random.choice(['normal', 'alt'])
            y = random.choice(range(0, tela.height))
            nova_nave = NaveInimiga(tela, configs, tipo, tela.width, y)
            naves.add(nova_nave)

            #nova_nuvem = Nuvem(tela, configs, tela.width, 10)
            #nuvens.add(nova_nuvem)

        if ticks % 70 == 0:
            for nave in naves:
                nave.atirar(balas_inimigas)

            #for nuvem in nuvens:
                #nuvem.jogar_raio(raios)

        if ticks % (10*40) == 0:
            naves.empty()
            balas_inimigas.empty()
            nuvens.empty()
            raios.empty()
            balas_player.empty()

        if player.vida <= 0:
            derrota = True
    
        player.mover()
        player.atirar(balas_player)
        balas_player.update()

        naves.update()
        balas_inimigas.update()
        nuvens.update()
        raios.update()

        player.draw()
        naves.draw(tela)
        balas_inimigas.draw(tela)
        nuvens.draw(tela)
        raios.draw(tela)
        balas_player.draw(tela)
        
        pygame.display.update()
    
        clk.tick(40)
        ticks += 1

run_game()