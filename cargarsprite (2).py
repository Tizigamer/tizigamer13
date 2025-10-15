import pygame
import time
import math
import sys  # Importar sys para un manejo de errores más limpio
import random

# 1. Inicializar Pygame
pygame.init()

# 2. Configurar la pantalla
fuente = pygame.font.Font(None, 36)
ancho_pantalla = 800
alto_pantalla = 600
pantalla = pygame.display.set_mode((ancho_pantalla, alto_pantalla))
pygame.display.set_caption("Mi primer juego con Pygame")

# 3. Cargar el sprite
# Asegúrate de que 'heroe.png', 'enemigo.png', 'npc.png' y 'pasto.jpg'
# estén en la misma carpeta que tu script.
try:
    # Intenta cargar las imágenes, si no existen se usará un color de reemplazo.
    heroe_imagen = pygame.image.load("heroe.png")
    enemy_imagen = pygame.image.load("enemigo.png")
    npc_imagen = pygame.image.load("npc.png")
    fondodepasto = pygame.image.load("pasto.jpg")
except pygame.error as e:
    # En un entorno de juego real, podrías usar un color si la imagen falla,
    # pero para el propósito de este script, saldremos si no se encuentran las imágenes
    # ya que son fundamentales.
    print(f"Error al cargar la imagen. Asegúrate de que los archivos 'heroe.png', 'enemigo.png', 'npc.png' y 'pasto.jpg' existen: {e}")
    pygame.quit()
    sys.exit()

# 4. Obtener el rectángulo de la imagen para posicionarla
heroe_rect = heroe_imagen.get_rect()
heroe_rect.center = (ancho_pantalla // 2, alto_pantalla // 2)

# El rectángulo del enemigo se usará para la colisión.
enemy_rect = enemy_imagen.get_rect()
enemy_rect.center = (ancho_pantalla // 4, alto_pantalla // 2)

npc_rect = npc_imagen.get_rect()
npc_rect.center = (ancho_pantalla // 2 + ancho_pantalla // 4, alto_pantalla // 2)


#definir velocidad del personaje
velocidad = 3
velocidad_enemigo = 1.0  # Usar flotante para la velocidad_enemigo
entero_velocidad_enemigo = int(velocidad_enemigo)
nivel = entero_velocidad_enemigo

# Lista para los proyectiles
# Los proyectiles ahora serán una lista de objetos o tuplas más detalladas
# para incluir su propio rectángulo de colisión.
# Para simplificar, usaremos: [x, y, dir_x, dir_y]
proyectiles = []

# Variable para rastrear si el enemigo está activo (para eliminarlo)
enemigo_activo = True


# 5. Bucle principal del juego
corriendo = True
while corriendo:
    entero_velocidad_enemigo = int(velocidad_enemigo)

    if nivel >= 10:  # Cambié a >= para asegurar que se detenga si es 10 o más
        corriendo = False
    nivel = entero_velocidad_enemigo

    # Manejar eventos (cerrar la ventana)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
        # Detectar clic del mouse
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            # Calcular dirección
            dx = mouse_x - heroe_rect.centerx
            dy = mouse_y - heroe_rect.centery
            distancia = math.hypot(dx, dy)
            if distancia == 0:
                distancia = 1
            velocidad_proyectil = 8
            dir_x = dx / distancia * velocidad_proyectil
            dir_y = dy / distancia * velocidad_proyectil
            # Agregar proyectil: [x, y, dir_x, dir_y]
            proyectiles.append([heroe_rect.centerx, heroe_rect.centery, dir_x, dir_y])

    teclas = pygame.key.get_pressed()

    #movimiento del personaje principal (y aumento de velocidad)
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        heroe_rect.x -= velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        heroe_rect.x += velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        heroe_rect.y -= velocidad
        velocidad_enemigo += 0.0009
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        heroe_rect.y += velocidad
        velocidad_enemigo += 0.0009

     # Mover proyectiles
    for proyectil in proyectiles:
        proyectil[0] += proyectil[2]
        proyectil[1] += proyectil[3]

    # --- LÓGICA DE COLISIÓN PROYECTIL-ENEMIGO ---
    proyectiles_a_mantener = []
    
    # Solo comprobamos si el enemigo está activo
    if enemigo_activo:
        enemigo_alcanzado = False
        
        for proyectil in proyectiles:
            # Crear un rectángulo temporal para el proyectil para la colisión
            # Usamos el mismo tamaño (4x4) que se dibuja.
            proyectil_rect = pygame.Rect(int(proyectil[0]), int(proyectil[1]), 4, 4)
            
            # Comprobar colisión
            if proyectil_rect.colliderect(enemy_rect):
                enemigo_alcanzado = True
                # NO se añade a proyectiles_a_mantener (se elimina)
            else:
                # El proyectil no chocó, lo mantenemos si está en pantalla
                if 0 <= proyectil[0] < ancho_pantalla and 0 <= proyectil[1] < alto_pantalla:
                    proyectiles_a_mantener.append(proyectil)

        proyectiles = proyectiles_a_mantener
        
        if enemigo_alcanzado:
            enemigo_activo = False  # El enemigo es eliminado
            print("¡Enemigo Eliminado!")
            # Si quieres que el juego termine al eliminar al enemigo:
            # corriendo = False
            
    else:
        # Si el enemigo ya fue eliminado, solo actualiza y filtra proyectiles
        proyectiles = [p for p in proyectiles if 0 <= p[0] < ancho_pantalla and 0 <= p[1] < alto_pantalla]

    # --- FIN LÓGICA DE COLISIÓN PROYECTIL-ENEMIGO ---


    # Si el jugador toca al enemigo, pierde (SOLO si el enemigo está activo)
    if enemigo_activo and enemy_rect.colliderect(heroe_rect): # Uso colliderect para una colisión más robusta
        corriendo = False
    nivel = entero_velocidad_enemigo

    # movimiento del enemigo (SOLO si el enemigo está activo)
    if enemigo_activo:
        if heroe_rect.x > enemy_rect.x:
            time.sleep(0.02)
            enemy_rect.x += entero_velocidad_enemigo
            velocidad_enemigo += 0.0009
        if heroe_rect.x < enemy_rect.x:
            time.sleep(0.02)
            enemy_rect.x -= entero_velocidad_enemigo
            velocidad_enemigo += 0.0009
        if heroe_rect.y > enemy_rect.y:
            time.sleep(0.02)
            enemy_rect.y += entero_velocidad_enemigo
            velocidad_enemigo += 0.0009
        if heroe_rect.y < enemy_rect.y:
            time.sleep(0.02)
            enemy_rect.y -= entero_velocidad_enemigo
            velocidad_enemigo += 0.0009


    # límites del mapa
    # Asumo que el tamaño de las imágenes es 32x32, como se infiere de los límites:
    # heroe_rect.width y heroe_rect.height son más seguros si el tamaño de la imagen es variable.
    # Pero mantendré el 32 por ahora para ser fiel al código original.
    tamano_sprite = 32
    if heroe_rect.x + tamano_sprite > ancho_pantalla:
        heroe_rect.x = ancho_pantalla - tamano_sprite
    if heroe_rect.x <= 0:
        heroe_rect.x = 0
    if heroe_rect.y + tamano_sprite > alto_pantalla:
        heroe_rect.y = alto_pantalla - tamano_sprite
    if heroe_rect.y <= 0:
        heroe_rect.y = 0


    # Si el nivel (velocidad entera del enemigo) alcanza la velocidad del héroe, aumenta la velocidad del héroe.
    if entero_velocidad_enemigo >= velocidad: # Uso >= por si la velocidad del enemigo aumenta más de 1 por paso
        velocidad += 1
        print(f"¡Velocidad del héroe aumentada a {velocidad}!")


    # 6. Dibujar en la pantalla
    # 17.9. Dibujar el relleno de la pantalla con la imagen del pasto
    ancho_pasto, alto_pasto = fondodepasto.get_size()
    for x in range(0, ancho_pantalla, ancho_pasto):
        for y in range(0, alto_pantalla, alto_pasto):
            pantalla.blit(fondodepasto, (x, y))

    # Dibujar el sprite en su posición
    pantalla.blit(heroe_imagen, heroe_rect)
    
    # Dibujar enemigo SOLAMENTE si está activo
    if enemigo_activo:
        pantalla.blit(enemy_imagen, enemy_rect)
        
    pantalla.blit(npc_imagen, npc_rect) # El NPC se dibuja siempre

    # Dibujar proyectiles (pequeños píxeles rojos)
    for proyectil in proyectiles:
        # Los proyectiles se dibujan como un Rect de 4x4
        pygame.draw.rect(pantalla, (255, 0, 0), (int(proyectil[0]), int(proyectil[1]), 4, 4))


    # 7. Actualizar la pantalla
    pygame.display.flip()


# 8. Salir de Pygame
if nivel >= 10:
    time.sleep(2)
pygame.quit()

# Mostrar el resultado final
print("Game Over")
print(f"Nivel: {nivel}")
if nivel >= 10:
    print("¡¡¡Ganaste!!!")
if not enemigo_activo:
    print("¡El enemigo principal fue derrotado!")