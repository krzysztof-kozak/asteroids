import pygame

from circleshape import CircleShape
from constants import SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            center=(self.position.x, self.position.y),
            radius=self.radius,
            width=SHOT_RADIUS,
        )

    def update(self, dt: float) -> None:
        velocity = self.velocity
        self.position += velocity * dt
