import sys
import pygame

from settings import Settings
from player import Player
from level import Level
from coin import Coin

class Game:

    def __init__(self):
        pygame.init()

        self.settings = Settings()
        self.clock = pygame.time.Clock()
        self.running = True

        self._create_window()

        self.level = Level(self.settings.tile_size, self.settings.wall_color)
        x, y = self.level.player_start
        self.player = Player(x, y, self.settings)

        self.score = 0
        self.coin = None
        self.font = pygame.font.Font(None, self.settings.font_size)
        self._spawn_coin()

    def _create_window(self):
        if self.settings.fullscreen:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            flags = pygame.RESIZABLE if self.settings.resizable else 0
            self.screen = pygame.display.set_mode((self.settings.width, self.settings.height), flags)

        pygame.display.set_caption(self.settings.title)

    def _toggle_fullscreen(self):
        self.settings.fullscreen = not self.settings.fullscreen
        self._create_window()

    def _spawn_coin(self):
        s = self.settings
        pos = self.level.random_free_cell(
            avoid_pos=self.player.pos,
            min_dist=s.coin_min_dist,
            max_dist=s.coin_max_dist,
        )

        if pos is None:
            pos = self.level.random_free_cell()

        self.coin = Coin(pos, s.coin_size, s.coin_color)

    def run(self):
        while self.running:
            dt = self.clock.tick(self.settings.fps) / 1000
            dt = min(dt, 0.05)

            self._handle_events()
            self._update(dt)
            self._draw()

        self._quit()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_F11:
                    self._toggle_fullscreen()

        self.player.handle_input()

    def _update(self, dt):
        self.player.update(dt, self.level.walls)

        if self.coin and self.player.rect.colliderect(self.coin.rect):
            self.score += 1
            self._spawn_coin()

    def _draw(self):
        self.screen.fill(self.settings.bg_color)
        self.level.draw(self.screen)
        if self.coin:
            self.coin.draw(self.screen)
        self.player.draw(self.screen)

        text = self.font.render(f"Монеты: {self.score}", True, self.settings.text_color)
        self.screen.blit(text, (20, 20))

        pygame.display.flip()

    def _quit(self):
        pygame.quit()
        sys.exit()