import sys, pygame
import random

# Configurações de constantes
FPS = 60
W_SIZE = W_WIDTH, W_HEIGHT = 640, 480
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
PINK = (255, 182, 193)
YELLOW = (255, 223, 0)
ORANGE = (255, 165, 0)
W_BGCOLOR = WHITE

pygame.init()

# --- FUNÇÕES PARA GERAR OS SPRITES NO PRÓPRIO CÓDIGO ---

def gerar_sprite_rato():
    # Cria uma superfície transparente para o rato
    surf = pygame.Surface((40, 30)).convert_alpha()
    surf.fill((0, 0, 0, 0)) # Fundo transparente
    
    # Corpo (Elipse cinza)
    pygame.draw.ellipse(surf, GRAY, (5, 5, 30, 20))
    # Orelhas (Círculos cinzas com interior rosa)
    pygame.draw.circle(surf, GRAY, (10, 10), 7)
    pygame.draw.circle(surf, PINK, (10, 10), 4)
    pygame.draw.circle(surf, GRAY, (30, 10), 7)
    pygame.draw.circle(surf, PINK, (30, 10), 4)
    # Olhos (Pontos pretos)
    pygame.draw.circle(surf, BLACK, (15, 15), 2)
    pygame.draw.circle(surf, BLACK, (25, 15), 2)
    # Nariz (Ponto rosa na ponta)
    pygame.draw.circle(surf, PINK, (20, 25), 3)
    
    return surf

def gerar_sprite_queijo():
    # Cria uma superfície transparente para o queijo
    surf = pygame.Surface((30, 30)).convert_alpha()
    surf.fill((0, 0, 0, 0)) # Fundo transparente
    
    # Corpo do queijo (Triângulo/Trapézio amarelo)
    pontos = [(15, 0), (30, 30), (0, 30)]
    pygame.draw.polygon(surf, YELLOW, pontos)
    
    # Buracos do queijo (Círculos laranjas)
    pygame.draw.circle(surf, ORANGE, (15, 15), 3)
    pygame.draw.circle(surf, ORANGE, (8, 22), 2)
    pygame.draw.circle(surf, ORANGE, (22, 20), 2.5)
    
    return surf

# ------------------------------------------------------

# Define tamanho e título da janela
SCREEN = pygame.display.set_mode(W_SIZE)
pygame.display.set_caption('Rato em busca do Queijo (Sprites Gerados)')

clock = pygame.time.Clock()

# GERA AS IMAGENS NO PRÓPRIO CÓDIGO (substituindo pygame.image.load)
rato = gerar_sprite_rato()
queijo = gerar_sprite_queijo()

# Captura os retângulos das imagens geradas
rato_rect = rato.get_rect()
queijo_rect = queijo.get_rect()

# Posicionamento inicial do rato
rato_rect.center = (W_WIDTH // 2, W_HEIGHT // 2)

# Posiciona o queijo em um local aleatório no início
queijo_rect.x = random.randint(0, W_WIDTH - queijo_rect.width)
queijo_rect.y = random.randint(0, W_HEIGHT - queijo_rect.height)

cont_comida = 1

while True:
   SCREEN.fill(W_BGCOLOR) # (re)colore fundo

   # Captura evento de fechar janela
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         pygame.quit()
         sys.exit()
   
   # Captura teclas pressionadas para mover o rato (com limites de tela)
   if pygame.key.get_focused():
      key = pygame.key.get_pressed()
      # Movimento para Esquerda
      if key[pygame.K_LEFT] and rato_rect.left > 0:
         rato_rect.move_ip(-5, 0)
      # Movimento para Direita
      if key[pygame.K_RIGHT] and rato_rect.right < W_WIDTH:
         rato_rect.move_ip(5, 0)
      # Movimento para Cima
      if key[pygame.K_UP] and rato_rect.top > 0:
         rato_rect.move_ip(0, -5)
      # Movimento para Baixo
      if key[pygame.K_DOWN] and rato_rect.bottom < W_HEIGHT:
         rato_rect.move_ip(0, 5)
   
   # Sua lógica de colisão manual
   if (
      (rato_rect.right > queijo_rect.left and rato_rect.left < queijo_rect.right) 
      and
      (rato_rect.bottom > queijo_rect.top and rato_rect.top < queijo_rect.bottom)
   ):
      print(f'O rato comeu {cont_comida} queijos!')
      cont_comida += 1
      
      # Move o queijo para um novo lugar aleatório após a colisão
      queijo_rect.x = random.randint(0, W_WIDTH - queijo_rect.width)
      queijo_rect.y = random.randint(0, W_HEIGHT - queijo_rect.height)

   # Redesenha os sprites gerados na tela
   SCREEN.blit(queijo, queijo_rect)
   SCREEN.blit(rato, rato_rect)
   
   pygame.display.update() # Atualiza a tela
   clock.tick(FPS)