import pygame

class EscenaInicio:
    def __init__(self, manager):
        self.manager = manager
        self.font = pygame.font.SysFont("Arial", 50)
        self.btn_font = pygame.font.SysFont("Arial", 40)

        self.title = self.font.render("Juego Estadístico", True, (255, 255, 255))
        self.title_rect = self.title.get_rect(center=(400,150))

        self.button = self.btn_font.render("Comenzar", True, (0,255,0))
        self.button_rect = self.button.get_rect(center=(400,350))

    def on_enter(self):
        print("🟢 Entraste a la pantalla de inicio")

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.button_rect.collidepoint(event.pos):
                print("➡️ Pasando al Bosque...")
                from scenes.escena_bosque import EscenaBosque
                self.manager.push(EscenaBosque(self.manager))

    def update(self, dt): pass

    def draw(self, screen):
        screen.fill((30,30,60))
        screen.blit(self.title, self.title_rect)
        screen.blit(self.button, self.button_rect)
