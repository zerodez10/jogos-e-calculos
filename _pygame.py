import pygame
import random
import sys

# Inicialização do Pygame
pygame.init()

# Dimensões da janela
LARGURA = 600
ALTURA = 400
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Desvie dos obstáculos")

# Cores
BRANCO = (255, 255, 255)
AZUL = (0, 0, 255)
VERMELHO = (255, 0, 0)
PRETO = (0, 0, 0)

# Jogador
player_tam = 50
player_x = LARGURA // 2 - player_tam // 2
player_y = ALTURA - player_tam - 10
player_vel = 7

# Obstáculos
obst_tam = 50
obst_vel = 5
obstaculos = []

# Pontuação
pontos = 0
fonte = pygame.font.SysFont(None, 36)

# Relógio
clock = pygame.time.Clock()

def desenhar_jogador(x, y):
    pygame.draw.rect(tela, AZUL, (x, y, player_tam, player_tam))

def desenhar_obstaculos(lista):
    for obst in lista:
        pygame.draw.rect(tela, VERMELHO, (obst[0], obst[1], obst_tam, obst_tam))

def criar_obstaculo():
    x = random.randint(0, LARGURA - obst_tam)
    y = -obst_tam
    return [x, y]

def mover_obstaculos(lista):
    for obst in lista:
        obst[1] += obst_vel

def remover_obstaculos(lista):
    return [obst for obst in lista if obst[1] < ALTURA]

def detectar_colisao(player_x, player_y, obstaculos):
    for obst in obstaculos:
        if (player_x < obst[0] + obst_tam and
            player_x + player_tam > obst[0] and
            player_y < obst[1] + obst_tam and
            player_y + player_tam > obst[1]):
            return True
    return False

def exibir_pontuacao(pontos):
    texto = fonte.render(f"Pontos: {pontos}", True, PRETO)
    tela.blit(texto, (10, 10))

# Loop principal
rodando = True
while rodando:
    tela.fill(BRANCO)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Controles
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and player_x > 0:
        player_x -= player_vel
    if teclas[pygame.K_RIGHT] and player_x < LARGURA - player_tam:
        player_x += player_vel

    # Criar novo obstáculo
    if random.randint(1, 20) == 1:
        obstaculos.append(criar_obstaculo())

    # Mover e desenhar
    mover_obstaculos(obstaculos)
    obstaculos = remover_obstaculos(obstaculos)

    desenhar_jogador(player_x, player_y)
    desenhar_obstaculos(obstaculos)
    exibir_pontuacao(pontos)

    # Colisão
    if detectar_colisao(player_x, player_y, obstaculos):
        print("Game Over! Pontuação final:", pontos)
        pygame.time.wait(2000)
        rodando = False

    pontos += 1
    pygame.display.update()
    clock.tick(30)

pygame.quit()
sys.exit()



