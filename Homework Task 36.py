import pygame
import sys

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
PLAYER_SPEED = 5
OTHER_SPEED = 2

class RectSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h, color, speed=0):
        super().__init__()
        self.image = pygame.Surface((w, h))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = speed
        self.vx = 0
        self.vy = 0

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Two Rectangular Sprites")
clock = pygame.time.Clock()

player = RectSprite(100, 100, 60, 60, (30, 144, 255))
other = RectSprite(500, 300, 80, 50, (220, 20, 60), OTHER_SPEED)
other.vx = OTHER_SPEED

all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(other)

def handle_player_input(sprite):
    keys = pygame.key.get_pressed()
    vx = 0
    vy = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        vx = -PLAYER_SPEED
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        vx = PLAYER_SPEED
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        vy = -PLAYER_SPEED
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        vy = PLAYER_SPEED
    sprite.vx = vx
    sprite.vy = vy

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    handle_player_input(player)

    other.rect.x += other.vx
    if other.rect.left <= 0 or other.rect.right >= SCREEN_WIDTH:
        other.vx = -other.vx

    all_sprites.update()

    if pygame.sprite.collide_rect(player, other):
        other.image.fill((255, 255, 0))
    else:
        other.image.fill((220, 20, 60))

    screen.fill((30, 30, 30))
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()

