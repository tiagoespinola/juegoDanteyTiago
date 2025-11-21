class SceneManager:
    def __init__(self, screen):
        self.screen = screen
        self.scenes = []

    def push(self, scene):
        self.scenes.append(scene)
        if hasattr(scene, "on_enter"):
            scene.on_enter()

    def pop(self):
        scene = self.scenes.pop()
        if hasattr(scene, "on_exit"):
            scene.on_exit()

    def handle_event(self, event):
        if self.scenes:
            self.scenes[-1].handle_event(event)

    def update(self, dt):
        if self.scenes:
            self.scenes[-1].update(dt)

    def draw(self):
        if self.scenes:
            self.scenes[-1].draw(self.screen)
