import pygame
from pygame.sprite import Sprite, Group
from configuracoes import Settings
from inimigos import Explosao
import random

class Nuvem(Sprite):
    def __init__(self, screen, configs: Settings, posx, posy):
        super(Nuvem, self).__init__()
        self.screen = screen
        self.configs = configs

        #configuracoes
        self.dano = configs.nuvem_dano
        self.speed = configs.nuvem_spd
        
        self.vai_soltar_powerup = random.random() < 0.5
        self.ja_jogou = False
        self.ja_soltou_powerup = False
        self.x_soltar_powerup = random.randint(120, configs.screen_width - 80)

        #imagem
        self.image = configs.imagem_nuvem.copy()
        self.image = pygame.transform.scale(self.image, configs.tam_nuvem)
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        #posicao inicial
        self.rect.x = posx
        self.rect.y = posy

    def draw(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        if self.rect.right < 0:
            self.kill() #para eles nao atirar de fora da tela 
        else:
            self.rect.x += self.speed

    def jogar_powerup(self, powerups: Group):
        if (self.vai_soltar_powerup and not self.ja_soltou_powerup and self.rect.centerx <= self.x_soltar_powerup ):
                powerups.add(Powerup(self.screen, self.configs, self))
                self.ja_soltou_powerup = True

class Powerup(Sprite):
    TIPOS = [
        "dano",
        "explosao",
        "invencibilidade",
        "aumento_tiro",
        "velocidade_tiro",
        "vida_extra",
    ]

    def __init__(
        self,
        screen: pygame.Surface,
        configs: Settings,
        nuvem,
        tipo: str | None = None,
    ):
        super().__init__()
        self.screen = screen
        self.configs = configs
        self.tipo = tipo if tipo in self.TIPOS else random.choice(self.TIPOS)

        caminho = f"images/powerups/powerup_{self.tipo}.png"
        self.image = pygame.image.load(caminho).convert_alpha()
        self.image = pygame.transform.scale(self.image, self.configs.tam_powerup)
        self.rect = self.image.get_rect(center=nuvem.rect.center)
        self.speed = self.configs.powerup_spd
        self.son = pygame.mixer.Sound("sounds/powerup.wav")


    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom > self.screen.get_height():
            self.kill()

    def draw(self):
        self.screen.blit(self.image, self.rect)

    def aplicar(self, player, naves, balas_inimigas, explosoes):
        self.son.play()
        acoes = {
            "dano": lambda: self.aumentar_dano(player),
            "explosao": lambda: self.explosao(player, naves, balas_inimigas, explosoes),
            "invencibilidade": lambda: self.invencibilidade(player),
            "aumento_tiro": lambda: self.aumento_tiro(player),
            "velocidade_tiro": lambda: self.aumentar_velocidade_tiros(player),
            "vida_extra": lambda: self.vida_extra(player),
        }
        acoes[self.tipo]()

    def aumentar_dano(self, player):
        player.dano += 1
        player.fim_dano = pygame.time.get_ticks() + self.configs.duracao_powerup

    def explosao(self, player, naves, balas_inimigas, explosoes):
        if len(naves) > 0:
            for nave in list(naves):
                exp = Explosao(self.screen, self.configs, nave.rect.x, nave.rect.top)
                explosoes.add(exp)
                nave.kill()
                player.pontos += 1
                if player.pontos % 10 == 0 and player.pontos != 0:
                    player.nivel += 1
                    self.configs.n += 1
                    self.configs.m += 1
            
            exp.son.play()
            
        for bala in list(balas_inimigas):
            bala.kill()

    def invencibilidade(self, player):
        player.set_invencivel(True)

    def aumento_tiro(self, player):
        player.nivel_tiro = min(3, player.nivel_tiro + 1)
        player.fim_aumento_tiro = pygame.time.get_ticks() + self.configs.duracao_powerup

    def aumentar_velocidade_tiros(self, player):
        player.velocidade_tiro += 3
        player.cooldown_tiro = max(100, player.cooldown_tiro - 35)
        player.fim_velocidade_tiro = pygame.time.get_ticks() + self.configs.duracao_powerup

    def vida_extra(self, player):
        player.vida += 1