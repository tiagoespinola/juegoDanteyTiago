import pygame

class EscenaVictoria:
    def __init__(self, manager):
        self.manager = manager
        self.font = pygame.font.SysFont("Arial", 50)

        self.text = self.font.render("🏆 ¡Ganaste!", True, (255, 255, 0))
        self.text_rect = self.text.get_rect(center=(400, 300))

    def on_enter(self):
        print("🏆 Victoria!")

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((20, 20, 20))
        screen.blit(self.text, self.text_rect)
