from circleshape import CircleShape
from constants import *
from logger import *
import pygame
import random

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
		surface = screen
		color = "white"
		pygame.draw.circle(surface, color, self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += (self.velocity * dt)

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			split_angle = random.uniform(20, 51)
			split_radius = self.radius - ASTEROID_MIN_RADIUS
			split_a = Asteroid(self.position.x, self.position.y, split_radius)
			split_b = Asteroid(self.position.x, self.position.y, split_radius)
			split_a.velocity = self.velocity.rotate(split_angle) * 1.2
			split_b.velocity = self.velocity.rotate(split_angle * -1) * 1.2
