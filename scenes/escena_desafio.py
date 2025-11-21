import pygame

class EscenaDesafio:
    def __init__(self, manager):
        self.manager = manager
        self.font = pygame.font.SysFont("Arial", 32)

        self.q = self.font.render("¿Cuál es la media de 2,4,6,8?", True, (255,255,255))
        self.q_rect = self.q.get_rect(center=(400,150))

        self.op_a = self.font.render("A) 4", True, (0,255,0))
        self.op_b = self.font.render("B) 5", True, (0,255,0)) # correcta
        self.op_c = self.font.render("C) 6", True, (0,255,0))

        self.rect_a = self.op_a.get_rect(center=(400,300))
        self.rect_b = self.op_b.get_rect(center=(400,350))
        self.rect_c = self.op_c.get_rect(center=(400,400))

    def on_enter(self):
        print("📊 Entraste al desafío")

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect_b.collidepoint(event.pos):
                print("✅ Correcto")
                from scenes.escena_victoria import EscenaVictoria
                self.manager.push(EscenaVictoria(self.manager))
            else:
                print("❌ Incorrecto")

    def update(self, dt): pass

    def draw(self, screen):
        screen.fill((80,40,120))
        screen.blit(self.q, self.q_rect)
        screen.blit(self.op_a, self.rect_a)
        screen.blit(self.op_b, self.rect_b)
        screen.blit(self.op_c, self.rect_c)
