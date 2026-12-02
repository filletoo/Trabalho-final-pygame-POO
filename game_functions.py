import sys
from pygame.sprite import Group
import pygame
from player import Aviao
from configuracoes import Settings
from inimigos import NaveInimiga
import random
from pensa_num_nome import Explosao

def check_eventos(evento, player: Aviao):
    check_keydown_events(evento, player)
    check_keyup_events(evento, player)

def check_keydown_events(evento, player: Aviao):
   if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_d:
            player.moving_right = True
            player.moving_left = False

        if evento.key == pygame.K_a:
            player.moving_left = True
            player.moving_right = False

        if evento.key == pygame.K_w:
            player.moving_up = True
            player.moving_down = False
        
        if evento.key == pygame.K_s:
            player.moving_down = True
            player.moving_up = False

        if evento.key == pygame.K_SPACE:
            player.atirando = True

        if evento.key == pygame.K_q or evento.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
        if evento.key == pygame.K_r:
            player.jogar_de_novo = True

        if evento.key == pygame.K_RETURN:
            player.jogar = True

def check_keyup_events(evento, player: Aviao):
   if evento.type == pygame.KEYUP:
        if evento.key == pygame.K_d:
            player.moving_right = False

        if evento.key == pygame.K_a:
            player.moving_left = False

        if evento.key == pygame.K_w:
            player.moving_up = False
        
        if evento.key == pygame.K_s:
            player.moving_down = False

        if evento.key == pygame.K_SPACE:
            player.atirando = False

        if evento.key == pygame.K_r:
            player.jogar_de_novo = False

def spawn_nave_wave(screen, naves: Group, ultimo_spawn, configs: Settings):
    time = pygame.time.get_ticks()
    if (time - ultimo_spawn >= configs.cooldown_nave_spawn):
        quant = random.choice(range(configs.n , configs.m))
        nave_h = configs.tam_nave[1]

        #escolhe quant posicoes para spawnar as naves
        posicoes = random.choices(range(nave_h//2, configs.screen_height - nave_h//2, int(nave_h*1.3)), k=quant)

        for p in posicoes:
           tipo = random.choice(['normal', 'alt'])
           nova_nave = NaveInimiga(screen, configs, tipo, configs.screen_width, p)
           naves.add(nova_nave)

        ultimo_spawn = time

    return ultimo_spawn

def check_colisoes(
    screen: pygame.Surface,
    configs,
    player: Aviao,
    naves: Group[NaveInimiga],
    balas_player: Group,
    balas_inimigas: Group,
    nuvens: Group,
    raios: Group,
    explosoes: Group
):
  # 1. Tiros do player acertando naves inimigas (usa a hitbox na ponta do tiro)
  acertos_naves = pygame.sprite.groupcollide(
      balas_player,
      naves,
      True,  # destrói o tiro ao acertar
      False,  # não destrói a nave imediatamente para descontar a vida
      collided=lambda bala, nave: bala.hitbox.colliderect(nave.rect),
  )
  for bala, naves_atingidas in acertos_naves.items():
    for nave in naves_atingidas:
      nave.vida -= bala.dano
      if nave.vida <= 0:
        explosao = Explosao(screen, configs, nave.rect.x, nave.rect.top)
        explosoes.add(explosao)
        nave.kill()
        explosao.son.play()
        player.pontos += 1
        if player.pontos % 10 == 0 and player.pontos != 0:
            player.nivel += 1
            configs.n += 1
            configs.m += 1

  # 2. Tiros inimigos acertando o player
  acertos_player = pygame.sprite.spritecollide(
      player,
      balas_inimigas,
      True,  # destrói o tiro inimigo ao acertar
      collided=lambda p, bala: p.rect.colliderect(bala.hitbox),
  )
  for bala in acertos_player:
    player.vida -= bala.dano
    player.son.play()    

  # 3. Colisão direta de naves, nuvens ou raios contra o player
  for nave in pygame.sprite.spritecollide(player, naves, True):
    player.vida -= nave.dano
    player.son.play() 

  for nuvem in pygame.sprite.spritecollide(player, nuvens, True):
    player.vida -= nuvem.dano
    player.son.play()

  for raio in pygame.sprite.spritecollide(player, raios, True):
    player.vida -= raio.dano
    player.son.play()
