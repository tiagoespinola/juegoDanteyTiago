import pygame

class EscenaBosque:
    def __init__(self, manager):
        self.manager = manager
        self.font = pygame.font.SysFont("Arial", 32)

        self.text = self.font.render("🌲 Bosque Estadístico", True, (255,255,255))
        self.text_rect = self.text.get_rect(center=(400,150))

        self.button = self.font.render("Ir al Desafío ➡️", True, (0,255,0))
        self.button_rect = self.button.get_rect(center=(400,350))

    def on_enter(self):
        print("🌲 Entraste al bosque")

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.button_rect.collidepoint(event.pos):
                print("➡️ Entrando al desafío...")
                from scenes.escena_desafio import EscenaDesafio
                self.manager.push(EscenaDesafio(self.manager))

    def update(self, dt): pass

    def draw(self, screen):
        screen.fill((40,90,40))
        screen.blit(self.text, self.text_rect)
        screen.blit(self.button, self.button_rect)
