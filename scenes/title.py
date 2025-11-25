import sys
import pygame

# Ruta al fondo (archivo subido)
BG_PATH = r"/mnt/data/A_2D_digital_graphic_design_of_a_game’s_welcome_sc.png"

# Configuración
WIDTH, HEIGHT = 1280, 720
FPS = 60

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Juego Estadístico - Entrada")
clock = pygame.time.Clock()

# Cargar background (escalar para cubrir la ventana)
try:
    bg = pygame.image.load(BG_PATH).convert()
    bg = pygame.transform.smoothscale(bg, (WIDTH, HEIGHT))
except Exception as e:
    print("No se pudo cargar la imagen de fondo:", e)
    bg = pygame.Surface((WIDTH, HEIGHT))
    bg.fill((22, 28, 45))  # fallback: color oscuro

# Fuentes
def load_font(size, bold=False):
    try:
        return pygame.font.SysFont("Segoe UI", size, bold=bold)
    except:
        return pygame.font.SysFont(None, size, bold=bold)

title_font = load_font(96, bold=True)
button_font = load_font(64, bold=True)
small_font = load_font(20)

# Colores
WHITE = (245, 245, 250)
BUTTON_GREEN = (22, 200, 93)
BUTTON_GREEN_HOVER = (30, 230, 120)
BUTTON_BG = (15, 16, 23, 200)  # not directly used (alpha shown via surface)
SHADOW = (0, 0, 0, 180)

# Botón
button_w, button_h = 520, 120
button_rect = pygame.Rect((WIDTH // 2 - button_w // 2, HEIGHT // 2 + 60), (button_w, button_h))
button_radius = 24

def draw_rounded_rect(surface, rect, color, radius):
    """Dibuja rectángulo con bordes redondeados (usa border_radius de pygame)."""
    pygame.draw.rect(surface, color, rect, border_radius=radius)

def draw_button(surface, rect, text, is_hovered):
    # sombra
    shadow_rect = rect.move(8, 10)
    s = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
    pygame.draw.rect(s, (0, 0, 0, 100), s.get_rect(), border_radius=button_radius)
    surface.blit(s, shadow_rect.topleft)

    # fondo del botón (ligeramente oscuro y semi-transparente)
    btn_surf = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
    base_color = (15, 17, 25, 240)
    pygame.draw.rect(btn_surf, base_color, btn_surf.get_rect(), border_radius=button_radius)
    # gradiente sutil (arriba a abajo)
    grad = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
    for y in range(rect.h):
        alpha = int(6 * (y / rect.h))  # sutil
        pygame.draw.line(grad, (0, 0, 0, alpha), (0, y), (rect.w, y))
    btn_surf.blit(grad, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)
    surface.blit(btn_surf, rect.topleft)

    # texto
    color = BUTTON_GREEN_HOVER if is_hovered else BUTTON_GREEN
    text_surf = button_font.render(text, True, color)
    text_rect = text_surf.get_rect(center=rect.center)
    surface.blit(text_surf, text_rect)

def main_loop():
    running = True
    hover = False
    clicked = False

    while running:
        clock.tick(FPS)
        mx, my = pygame.mouse.get_pos()
        hover = button_rect.collidepoint((mx, my))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if hover:
                    clicked = True
                    # Aquí manejas la acción de "Comenzar"
                    print("Botón 'Comenzar' pulsado -> iniciar juego / cambiar escena")
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # Dibujado
        screen.fill((20, 24, 40))
        screen.blit(bg, (0, 0))

        # Capa oscura translúcida para contraste con texto
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((8, 10, 18, 120))  # rgba con alpha
        screen.blit(overlay, (0, 0))

        # Título
        title_surf = title_font.render("Juego Estadístico", True, WHITE)
        title_rect = title_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 120))
        screen.blit(title_surf, title_rect)

        # Subtítulo opcional
        subtitle = small_font.render("Una experiencia interactiva para aprender estadística", True, (200, 200, 210))
        subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, title_rect.bottom + 28))
        screen.blit(subtitle, subtitle_rect)

        # Botón "Comenzar"
        draw_button(screen, button_rect, "Comenzar", hover)

        # Feedback click (pequeña animación o indicador)
        if clicked:
            # Efecto rápido de confirmación
            confirm_surf = small_font.render("¡Comenzando...", True, (180, 255, 200))
            confirm_rect = confirm_surf.get_rect(center=(WIDTH // 2, button_rect.bottom + 30))
            screen.blit(confirm_surf, confirm_rect)
            # Podés resetear clicked si querés que solo aparezca una vez:
            # clicked = False

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main_loop()
