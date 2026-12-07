import sys
from pygame.sprite import Group
import pygame
from player import Aviao
from configuracoes import Settings
from inimigos import NaveInimiga, Explosao
import random
from nuvem import Nuvem, Powerup

def check_eventos(evento: pygame.Event, jogo):
    if evento.type == pygame.KEYDOWN:
        check_keydown_events(evento, jogo.player)

    elif evento.type == pygame.KEYUP:
        check_keyup_events(evento, jogo.player)
        
    elif evento.type == pygame.MOUSEBUTTONDOWN:
        check_mouse_events(jogo.player, jogo)

def check_keydown_events(evento, player: Aviao):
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

def check_mouse_events(player: Aviao, jogo):
    mouse_x, mouse_y = pygame.mouse.get_pos()

    for b in jogo.menu.botoes:
        botao_clickado = b.rect.collidepoint(mouse_x, mouse_y)

        if botao_clickado and not player.jogar:
            if b.nome == 'botao_jogar':
                player.jogar = True

            elif b.nome == 'botao_sair':
                jogo.quit = True
        
def spawn_nave_wave(screen, naves: Group, ultimo_spawn, configs: Settings):
    time = pygame.time.get_ticks()
    if (time - ultimo_spawn >= configs.cooldown_nave_spawn):
        quant = random.choice(range(configs.n , configs.m + 1))
        nave_h = configs.tam_nave[1]
        desl = random.randint(0, 100)
        
        #escolhe quant posicoes para spawnar as naves
        posicoes = range(nave_h//2 + desl, configs.screen_height - nave_h//2, int(nave_h*1.5))
        if len(posicoes) < quant:
           posicoes = random.sample(posicoes, len(posicoes))
        else:
           posicoes = random.sample(posicoes, quant)

        for p in posicoes:
           #triplo de chance de spawnar uma normal
           tipo = random.choices(['normal', 'alt'], [5, 1], k=1)[0]
           nova_nave = NaveInimiga(screen, configs, tipo, configs.screen_width, p)
           naves.add(nova_nave)

        ultimo_spawn = time

    return ultimo_spawn

def spawn_nuvem(screen: pygame.Surface, nuvens: Group[Nuvem], ultimo_spawn, configs: Settings):
    time = pygame.time.get_ticks()
    
    if (time - ultimo_spawn >= configs.cooldown_nuvem_spawn):
        spawnar = random.random() >= 0.4
        if spawnar:
            nuvem = Nuvem(screen, configs, configs.screen_width, 0)
            nuvens.add(nuvem)

        ultimo_spawn = time
        
    return ultimo_spawn

def naves_atirar(naves, balas):
    for nave in naves:
        nave.atirar(balas)

def nuvens_jogar_powerup(nuvens, powerups):
    for n in nuvens:
        n.jogar_powerup(powerups)

def check_colisoes(
    screen: pygame.Surface,
    configs,
    player: Aviao,
    naves: Group[NaveInimiga],
    balas_player: Group,
    balas_inimigas: Group,
    powerups: Group[Powerup],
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
      nave.danificar(bala.dano)
      if nave.vida <= 0:
        explosao = Explosao(screen, configs, nave.rect.x, nave.rect.top)
        explosoes.add(explosao)
        explosao.son.play()
        nave.kill()
        player.pontos += 1

        if player.pontos % 10 == 0 and player.pontos != 0:      
            player.nivel += 1
            configs.n = min(5, configs.n + 1)
            configs.m = min(5, configs.m + 1)

        if player.pontos % 20 == 0 and player.pontos != 0:
            configs.nave_spd = -(min(7, -configs.nave_spd*1.5))
            configs.cooldown_tiro_naves = max(1500, configs.cooldown_tiro_naves - 2500*0.8)

  for powerup in pygame.sprite.spritecollide(player, powerups, True):
      powerup.aplicar(player, naves, balas_inimigas, explosoes)       

  # 2. Tiros inimigos acertando o player
  acertos_player = pygame.sprite.spritecollide(
      player,
      balas_inimigas,
      True,  # destrói o tiro inimigo ao acertar
      collided=lambda p, bala: p.rect.colliderect(bala.hitbox),
  )

  if not player.invencivel:
    for bala in acertos_player:
        player.danificar(bala.dano)
        player.son.play()    
  
    # 3. Colisão direta de naves contra o player
    for nave in pygame.sprite.spritecollide(player, naves, True):
        player.danificar(nave.dano)
        player.son.play() 

 
        
