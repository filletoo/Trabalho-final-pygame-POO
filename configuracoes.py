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
        self.nave_angle = 30
        self.nave_tiros = 3

        #tamanhos (largura, altura)
        self.tam_player = (125, 40)
        self.tam_tiro_nave = (40, 25)
        self.tam_nave = (160, 60)
        self.tam_tiro_player = (25, 15)
        self.tam_nuvem = (100, 70)
        self.tam_fum = (800,600)
        self.tam_vida = (40,40)
        self.tam_pontos = (30,30)
        self.tam_menu = (800,600)
        self.tam_explosao = (100, 100)
        self.tam_nivel =(180,45)
        self.tam_powerup = (38, 38)
        self.tam_botao = (200, 100)

        #cooldowns e timers
        self.cooldown_nave_spawn = 5000 #ms
        self.cooldown_tiro_naves = 4000 
        self.cooldown_nuvem_spawn = 4000
        self.duracao_inv = 3000
        self.duracao_powerup = 6000
        self.explosao_duracao = 500

    def inicializar_imagens(self):
        if pygame.display.get_init():
            self.imagem_tiros_naves = pygame.image.load("images/bullet.png").convert_alpha()
            self.imagem_aviao = pygame.image.load("images/aviao.png").convert_alpha()
            self.imagem_nave = pygame.image.load("images/nave.png").convert_alpha()
            print("Display init:", pygame.display.get_init())
            print("Surface:", pygame.display.get_surface())
            self.imagem_tiros_naves = pygame.image.load("images/bala.png").convert_alpha()
            self.imagem_aviao = pygame.image.load("images/player.png").convert_alpha()
            self.imagem_nave = pygame.image.load("images/nave_normal.png").convert_alpha()
            #self.imagem_tripla = pygame.image.load("images/nave_tripla.png").convert_alpha()
            self.imagem_nuvem = pygame.image.load("images/nuvem.png").convert_alpha()
            self.imagem_tiro_player = pygame.image.load("images/tiro.png").convert_alpha()
            #self.image_menu = pygame.image.load("images/menu.png").convert_alpha()
