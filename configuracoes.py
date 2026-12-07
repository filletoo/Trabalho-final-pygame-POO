import pygame

class Settings():
    def __init__(self):
        #configurações da tela
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (230,230,230)

        #cores
        self.vermelho = (255, 0, 0)
        self.azul_marinho = (0, 51, 102)
        self.dorado = (211, 175, 55)
        
        #velocidades
        self.fundo_spd = -1
        self.player_spd = 10
        self.nave_spd = -3
        self.nuvem_spd = -5

        self.tiro_player_spd = 12
        self.tiro_nave_spd = 5
        self.powerup_spd = 3

        #vidas e danos
        self.player_vida = 5
        self.nave_vida = 2
        
        self.player_dano = 1
        self.nave_dano = 1
        self.nuvem_dano = 2
        self.kill = 0

        #pontuacao
        self.pontos = 0
        self.nivel = 1
        self.n = 1
        self.m = 3

        #angulo de tiro da nave alternativa
        self.nave_angle = 60
        self.nave_tiros = 3

        #tamanhos (largura, altura)
        self.tam_player = (110, 30)
        self.tam_tiro_nave = (40, 20)
        self.tam_nave = (160, 60)
        self.tam_tiro_player = (25, 15)
        self.tam_nuvem = (100, 70)
        self.tam_fum = (800,600)
        self.tam_vida = (40,40)
        self.tam_pontos = (30,30)
        self.tam_menu = ( self.screen_width,self.screen_height)
        self.tam_explosao = (100, 100)
        self.tam_nivel =(180,45)
        self.tam_powerup = (38, 38)
        self.tam_botao = (400, 200)

        #configuração do menu
        self.largura_botao = 200        
        self.posy_botao = 200
        self.posx_botao_jogar = -90
        self.posx_botao_sair = 90        

        #cooldowns e timers
        self.cooldown_nave_spawn = 4000 #ms
        self.cooldown_tiro_naves = 2500
        self.cooldown_nuvem_spawn = 4000
        self.duracao_inv = 3000
        self.duracao_powerup = 6000
        self.explosao_duracao = 500

    def inicializar_imagens(self):
        if pygame.display.get_init():
            self.imagem_tiros_naves = pygame.image.load("images/jogador_e_inimigos/bala.png").convert_alpha()
            self.imagem_aviao = pygame.image.load("images/jogador_e_inimigos/player.png").convert_alpha()
            self.imagem_nave_normal = pygame.image.load("images/jogador_e_inimigos/nave_normal.png").convert_alpha()
            self.imagem_nave_alt = pygame.image.load("images/jogador_e_inimigos/nave_tripla.png").convert_alpha()
            self.imagem_nuvem = pygame.image.load("images/jogador_e_inimigos/nuvem.png").convert_alpha()
            self.imagem_tiro_player = pygame.image.load("images/jogador_e_inimigos/tiro.png").convert_alpha()
            self.imagem_menu = pygame.image.load("images/menus_e_huds/menu.png").convert_alpha()
