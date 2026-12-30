import random
import sys

import pygame

WIDTH, HEIGHT = 400, 600
GROUND = 540
FPS = 60


class Bird:
    def __init__(self):
        self.x = 90
        self.y = HEIGHT // 2
        self.speed = 0
        self.radius = 15

    def jump(self):
        self.speed = -7

    def move(self):
        self.speed += 0.4
        self.y += self.speed

    def rect(self):
        return pygame.Rect(self.x - 12, int(self.y) - 12, 24, 24)

    def draw(self, screen):
        pos = (self.x, int(self.y))
        pygame.draw.circle(screen, (255, 215, 0), pos, self.radius)
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 6, int(self.y) - 5), 3)
        pygame.draw.polygon(screen, (255, 100, 0), [
            (self.x + 13, self.y), (self.x + 24, self.y + 4), (self.x + 13, self.y + 8)])


class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = 65
        self.gap = 160
        self.top = random.randint(60, GROUND - self.gap - 60)
        self.passed = False

    def move(self):
        self.x -= 3

    def rects(self):
        bottom = self.top + self.gap
        return (pygame.Rect(self.x, 0, self.width, self.top),
                pygame.Rect(self.x, bottom, self.width, GROUND - bottom))

    def draw(self, screen):
        for rect in self.rects():
            pygame.draw.rect(screen, (60, 170, 60), rect)
            pygame.draw.rect(screen, (30, 100, 30), rect, 3)


def draw_cloud(screen, x, y, size):
    if size < 8:  # base case
        return
    pygame.draw.circle(screen, (255, 255, 255), (x, y), size)
    draw_cloud(screen, x - size, y + 5, size * 2 // 3)
    draw_cloud(screen, x + size, y + 5, size * 2 // 3)


def is_collision(bird, pipes):
    if bird.y - bird.radius < 0 or bird.y + bird.radius > GROUND:
        return True
    return any(bird.rect().colliderect(r) for p in pipes for r in p.rects())


def draw_text(screen, text, size, y):
    image = pygame.font.Font(None, size).render(text, True, (0, 0, 0))
    screen.blit(image, image.get_rect(center=(WIDTH // 2, y)))


def new_game():
    return Bird(), [Pipe(WIDTH + i * 220) for i in range(3)], 0


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Flappy Bird")
    clock = pygame.time.Clock()

    bird, pipes, score = new_game()
    best = 0
    state = "start"

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if state == "over":
                    bird, pipes, score = new_game()
                    state = "start"
                else:
                    state = "play"
                    bird.jump()

        if state == "play":
            bird.move()
            for pipe in pipes:
                pipe.move()
                if not pipe.passed and pipe.x + pipe.width < bird.x:
                    pipe.passed = True
                    score += 1
                    best = max(best, score)
            if pipes[0].x + pipes[0].width < 0:
                pipes.pop(0)
                pipes.append(Pipe(pipes[-1].x + 220))
            if is_collision(bird, pipes):
                state = "over"

        screen.fill((135, 206, 235))
        draw_cloud(screen, 90, 100, 30)
        draw_cloud(screen, 300, 180, 24)
        for pipe in pipes:
            pipe.draw(screen)
        pygame.draw.rect(screen, (222, 184, 135), (0, GROUND, WIDTH, HEIGHT - GROUND))
        bird.draw(screen)
        draw_text(screen, str(score), 60, 40)

        if state == "start":
            draw_text(screen, "Press SPACE to start", 36, 380)
        elif state == "over":
            draw_text(screen, "Game Over", 60, 260)
            draw_text(screen, f"Best: {best}", 36, 305)
            draw_text(screen, "SPACE to restart", 32, 345)

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()