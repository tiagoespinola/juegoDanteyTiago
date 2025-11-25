import pygame
from engine.scene_manager import Scene
from scenes.escena_bosque import EscenaBosque

class EscenaInicio(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        self.font = pygame.font.SysFont("Arial", 48)

        self.title = self.font.render("🎮 Juego Estadístico", True, (255,255,0))
        self.title_rect = self.title.get_rect(center=(400,150))

        self.btn = pygame.font.SysFont("Arial", 36).render("Entrar al Bosque 🌲", True, (0,255,0))
        self.btn_rect = self.btn.get_rect(center=(400,350))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.btn_rect.collidepoint(event.pos):
                self.manager.push(EscenaBosque(self.manager))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((30,30,80))
        screen.blit(self.title, self.title_rect)
        screen.blit(self.btn, self.btn_rect)
