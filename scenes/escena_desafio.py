import pygame

# Colores
BLANCO = (255, 255, 255)
VERDE = (0, 255, 100)
VERDE_HOVER = (120, 255, 160)
MORADO_OSCURO = (60, 25, 90)
MORADO_CLARO = (100, 45, 130)

class EscenaDesafio:
    def __init__(self, manager):
        self.manager = manager
        self.font_title = pygame.font.SysFont("Arial", 48, bold=True)
        self.font_opt = pygame.font.SysFont("Arial", 38, bold=True)

        # Pregunta
        self.q = self.font_title.render("¿Cuál es la media de 2, 4, 6, 8?", True, BLANCO)
        self.q_rect = self.q.get_rect(center=(400, 150))

        # Opciones
        self.opciones = [
            ("A) 4", False),
            ("B) 5", True),   # Correcta
            ("C) 6", False)
        ]

        self.botones = []
        y = 280

        for texto, es_correcta in self.opciones:
            surface = self.font_opt.render(texto, True, VERDE)
            rect = surface.get_rect(center=(400, y))
            self.botones.append([texto, surface, rect, es_correcta])
            y += 70

    def on_enter(self):
        print("📊 Entraste al desafío")

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for texto, surface, rect, correcta in self.botones:
                if rect.collidepoint(event.pos):
                    if correcta:
                        print("✅ Correcto")
                        from scenes.escena_victoria import EscenaVictoria
                        self.manager.push(EscenaVictoria(self.manager))
                    else:
                        print("❌ Incorrecto")

    def update(self, dt):
        # Hover de botones
        mouse = pygame.mouse.get_pos()
        for i in range(len(self.botones)):
            texto, surface, rect, correcta = self.botones[i]
            color = VERDE_HOVER if rect.collidepoint(mouse) else VERDE
            self.botones[i][1] = self.font_opt.render(texto, True, color)

    def draw(self, screen):
        # Fondo degradado manual
        for y in range(600):
            color = (
                int(MORADO_OSCURO[0] + (MORADO_CLARO[0] - MORADO_OSCURO[0]) * (y / 600)),
                int(MORADO_OSCURO[1] + (MORADO_CLARO[1] - MORADO_OSCURO[1]) * (y / 600)),
                int(MORADO_OSCURO[2] + (MORADO_CLARO[2] - MORADO_OSCURO[2]) * (y / 600)),
            )
            pygame.draw.line(screen, color, (0, y), (800, y))

        screen.blit(self.q, self.q_rect)

        # Dibujar botones
        for texto, surface, rect, correcta in self.botones:
            screen.blit(surface, rect)
