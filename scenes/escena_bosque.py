import pygame

class EscenaBosque:
    def __init__(self, manager):
        self.manager = manager

        # Fuentes
        self.title_font = pygame.font.SysFont("Arial", 60, bold=True)
        self.button_font = pygame.font.SysFont("Arial", 40)

        # Título
        self.title = self.title_font.render("🌲 Bosque Estadístico", True, (255, 255, 255))
        self.title_rect = self.title.get_rect(center=(400, 180))

        # Botón
        self.button_text = self.button_font.render("Ir al Desafío", True, (255, 255, 255))
        self.button_rect = pygame.Rect(0, 0, 280, 70)
        self.button_rect.center = (400, 360)

    def on_enter(self):
        print("🌲 Entraste al bosque")

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.button_rect.collidepoint(event.pos):
                print("➡️ Entrando al desafío...")
                from scenes.escena_desafio import EscenaDesafio
                self.manager.push(EscenaDesafio(self.manager))

    def update(self, dt):
        pass

    def draw(self, screen):
        # --- Fondo con degradado ---
        for y in range(600):
            color = (20, 80 + y // 10, 20)
            pygame.draw.line(screen, color, (0, y), (800, y))

        # Título
        screen.blit(self.title, self.title_rect)

        # Detectar hover del mouse
        mouse = pygame.mouse.get_pos()
        hover = self.button_rect.collidepoint(mouse)

        # Botón (hover o normal)
        color = (0, 180, 0) if hover else (0, 140, 0)
        pygame.draw.rect(screen, color, self.button_rect, border_radius=15)

        # Borde del botón
        pygame.draw.rect(screen, (255, 255, 255), self.button_rect, 3, border_radius=15)

        # Texto del botón
        text_rect = self.button_text.get_rect(center=self.button_rect.center)
        screen.blit(self.button_text, text_rect)
