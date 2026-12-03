import math

import pygame

class Player:

    def __init__(self, x, y, settings):
        s = settings
        self.color = s.player_color
        self.length = s.car_length
        self.width = s.car_width

        self.acceleration = s.car_acceleration
        self.brake = s.car_brake
        self.friction = s.car_friction
        self.max_speed = s.car_max_speed
        self.max_reverse = s.car_max_reverse
        self.turn_speed = s.car_turn_speed

        self.pos = pygame.Vector2(x, y)
        self.angle = 0.0
        self.speed = 0.0

        # Ввод
        #вперёд - 1, назад = -1
        self.throttle = 0
        #вправо - ё1, влево = -1
        self.steer = 0

        self.rect = pygame.Rect(0, 0, self.width, self.width)
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    def _car_image(self):
        image = pygame.Surface((self.length, self.width), pygame.SRCALPHA)
        pygame.draw.rect(image, self.color,(0, 0, self.length, self.width), border_radius=6)

        glass_w = self.length // 4
        pygame.draw.rect(image, (170, 220, 255),(self.length - glass_w - 8, 4, glass_w, self.width - 8), border_radius=3)

        return image

    def handle_input(self):

        keys = pygame.key.get_pressed()

        self.throttle = int(keys[pygame.K_w] or keys[pygame.K_UP]) - int(keys[pygame.K_s] or keys[pygame.K_DOWN])
        self.steer = int(keys[pygame.K_d] or keys[pygame.K_RIGHT]) - int(keys[pygame.K_a] or keys[pygame.K_LEFT])

    def update(self, dt, walls):
        self._update_speed(dt)
        self._update_angle(dt)
        self._move(dt, walls)

    def _update_speed(self, dt):
        if self.throttle > 0:
            rate = self.brake if self.speed < 0 else self.acceleration
            self.speed += rate * dt

        elif self.throttle < 0:
            rate = self.brake if self.speed > 0 else self.acceleration * 0.6
            self.speed -= rate * dt

        else:
            drag = self.friction * dt
            if abs(self.speed) <= drag:
                self.speed = 0
            else:
                self.speed -= math.copysign(drag, self.speed)

        self.speed = max(-self.max_reverse, min(self.speed, self.max_speed))

    def _update_angle(self, dt):
        speed_factor = max(-1, min(self.speed / 100, 1))
        self.angle += self.steer * self.turn_speed * speed_factor * dt

    def _move(self, dt, walls):
        forward = pygame.Vector2(1, 0).rotate(self.angle)
        velocity = forward * self.speed

        self.pos.x += velocity.x * dt
        self.rect.centerx = round(self.pos.x)
        if self._collide(walls, "x"):
            self.speed *= 0.5

        self.pos.y += velocity.y * dt
        self.rect.centery = round(self.pos.y)
        if self._collide(walls, "y"):
            self.speed *= 0.5

    def _collide(self, walls, axis):
        hit = False
        for wall in walls:
            if not self.rect.colliderect(wall):
                continue
            hit = True

            if axis == "x":
                if self.rect.centerx < wall.centerx:
                    self.rect.right = wall.left
                else:
                    self.rect.left = wall.right
                self.pos.x = self.rect.centerx
            else:
                if self.rect.centery < wall.centery:
                    self.rect.bottom = wall.top
                else:
                    self.rect.top = wall.bottom
                self.pos.y = self.rect.centery
        return hit

    def draw(self, surface):
        image = pygame.transform.rotate(self._car_image(), -self.angle)
        rect = image.get_rect(center=self.rect.center)
        surface.blit(image, rect)