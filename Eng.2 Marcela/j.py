import pygame
import sys
import os
import random

pygame.init()

# ================================
# CONFIGURAÇÃO DA JANELA
# ================================
LARGURA = 630
ALTURA = 285
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Corrida Infinita - Dino Game")
try:
    fundo_A = pygame.image.load("sprite001.png").convert()
except pygame.error as e:
    print(f"Erro ao carregar fundo_A: {e}")
    sys.exit()

# ================================
# CARREGAR SPRITES PRINCIPAL (17 FRAMES)
# ================================
frames = []
for i in range(17):
    caminho = os.path.join("sprite", f"sprite_{i:02}.png")
    if os.path.exists(caminho):
        img = pygame.image.load(caminho).convert_alpha()
        img = pygame.transform.scale_by(img, 0.2)
        frames.append(img)

# ================================
# CARREGAR SPRITES INIMIGO (6 FRAMES)
# ================================
frames_inimigo = []
for i in range(6):
    caminho = os.path.join("inimigo", f"sprite_{i}.png")
    if os.path.exists(caminho):
        img = pygame.image.load(caminho).convert_alpha()
        img = pygame.transform.scale_by(img, 0.3)
        frames_inimigo.append(img)

# Verifica se os frames foram carregados
if not frames or not frames_inimigo:
    print("ERRO: Sprites principais ou inimigos não carregados.")
    sys.exit()

# ================================
# CONFIGURAÇÃO PLAYER
# ================================
player_frame = 0
contador_animacao = 0
velocidade_animacao = 0.15
sprite_img = frames[player_frame]
sprite_rect = sprite_img.get_rect()
sprite_rect.midbottom = (150, ALTURA - 10)

player_y = sprite_rect.bottom
gravidade = 0.5
velocidade_y = 0
forca_pulo = -10
pulou = 0  # pulo duplo

# Hitbox do player
player_hitbox = pygame.Rect(sprite_rect.left + 10, sprite_rect.top + 5,
                            sprite_rect.width - 20, sprite_rect.height - 5)

# ================================
# CONFIGURAÇÃO INIMIGOS
# ================================
inimigos = []

def reset_inimigos():
    global inimigos
    inimigos = []
    for i in range(3):
        x = LARGURA + i * 250 + random.randint(0, 50)
        y = ALTURA - 150
        inimigos.append([x, y])

reset_inimigos()
inimigo_vel = 5

# ================================
# PONTUAÇÃO
# ================================
pontos = 0
fonte_pontos = pygame.font.SysFont("Arial", 28, True)
fonte_gameover = pygame.font.SysFont("Arial", 48, True)

# ================================
# RELÓGIO
# ================================
clock = pygame.time.Clock()
game_over = False

# ================================
# LOOP PRINCIPAL
# ================================
while True:
    clock.tick(60)
    tela.blit(fundo_A, (0, 0))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if not game_over:
                if evento.key == pygame.K_SPACE:
                    if player_y >= ALTURA - 10:
                        velocidade_y = forca_pulo
                        pulou = 1
                    elif pulou == 1:
                        velocidade_y = forca_pulo
                        pulou = 2
            elif evento.key == pygame.K_r:
                player_y = ALTURA - 10
                velocidade_y = 0
                pontos = 0
                reset_inimigos()
                player_frame = 0
                contador_animacao = 0
                pulou = 0
                game_over = False

    if not game_over:
        # MOVIMENTO DO PLAYER
        velocidade_y += gravidade
        player_y += velocidade_y
        if player_y >= ALTURA - 10:
            player_y = ALTURA - 10
            velocidade_y = 0
            pulou = 0

        sprite_rect.midbottom = (150, player_y)
        player_hitbox.topleft = (sprite_rect.left + 10, sprite_rect.top + 5)
        player_hitbox_novo = player_hitbox.inflate(-50, -100)


        # ANIMAÇÃO DO PLAYER
        contador_animacao += velocidade_animacao
        if contador_animacao >= 1:
            contador_animacao = 0
            player_frame = (player_frame + 1) % len(frames)
        sprite_img = frames[player_frame]

        # MOVIMENTO, COLISÃO E DESENHO DOS INIMIGOS
        for inimigo in inimigos:
            inimigo[0] -= inimigo_vel
            if inimigo[0] < -50:
                inimigo[0] = LARGURA + random.randint(300, 600)

            # Hitbox do inimigo IGUAL AO SPRITE (colisão apenas se tocar)
            rect_inimigo = frames_inimigo[0].get_rect(topleft=(inimigo[0], inimigo[1]))
            rect_inimigo_novo = rect_inimigo.inflate(-200,-110)


            # COLISÃO REAL: apenas se o player tocar no inimigo
            if player_hitbox_novo.colliderect(rect_inimigo_novo):
                game_over = True
                break

            tela.blit(frames_inimigo[0], (inimigo[0], inimigo[1]))

        # PONTUAÇÃO
        pontos += 0.1

        tela.blit(sprite_img, sprite_rect)
        texto_pontos = fonte_pontos.render(f"Pontos: {int(pontos)}", True, (255, 255, 255))
        tela.blit(texto_pontos, (10, 10))

    else:
        texto_go = fonte_gameover.render("GAME OVER", True, (255, 0, 0))
        tela.blit(texto_go, (LARGURA // 2 - texto_go.get_width() // 2, ALTURA // 2 - 50))
        texto_reiniciar = fonte_pontos.render("Pressione R para reiniciar", True, (255, 255, 255))
        tela.blit(texto_reiniciar, (LARGURA // 2 - texto_reiniciar.get_width() // 2, ALTURA // 2 + 20))

    pygame.display.flip()


