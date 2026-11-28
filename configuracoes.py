
class Settings():
    def __init__(self):
        """Inicializa as configurações estáticas do jogo."""
        #configurações da tela
        self.screen_width = 800
        self.screen_height = 600
        self.bg_color = (230,230,230)

        #velocidades
        self.player_spd = 10
        self.nave_spd = -3
        self.nuvem_spd = -5
        self.bullet_spd = 5

        #vidas e danos
        self.player_vida = 5
        self.nave_vida = 2

        self.player_dano = 1
        self.nave_dano = 1
        self.nuvem_dano = 2

        #angulo de tiro da nave alternativa
        self.nave_angle = 30
        self.nave_tiros = 3

        #tamanhos (largura, altura)
        self.tam_player = (200, 100)
        self.tam_bullet = (50, 50)
        self.tam_nave = (200, 100)
        self.tam_nuvem = (100, 70)
        self.tam_raio = 50 #só a largura