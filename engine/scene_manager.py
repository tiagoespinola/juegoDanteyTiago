class Scene:
    def __init__(self, manager):
        self.manager = manager

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, screen):  # ← AHORA ACEPTA SCREEN
        pass


class SceneManager:
    def __init__(self, screen):
        self.screen = screen
        self.scenes = []

    def push(self, scene):
        self.scenes.append(scene)

    def pop(self):
        if self.scenes:
            self.scenes.pop()

    def handle_event(self, event):
        if self.scenes:
            self.scenes[-1].handle_event(event)

    def update(self, dt):
        if self.scenes:
            self.scenes[-1].update(dt)

    def draw(self):
        if self.scenes:
            # LLAMA A DRAW PASÁNDOLE SCREEN
            self.scenes[-1].draw(self.screen)
