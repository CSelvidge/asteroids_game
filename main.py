import pygame
import sys
from logger import *
from constants import *
from asteroidfield import *
from player import Player
from asteroid import Asteroid
from shot import Shot



def main():
    pygame.init()
    timer = pygame.time.Clock()
    dt = 0

    font = pygame.font.Font(None, 36)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable,)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()

    running = True

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Starting Asteroids!\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    score = 0

    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collision_checking(asteroid):
                log_event("player_hit")
                sys.exit("Game over!")
            for shot in shots:
                if shot.collision_checking(asteroid):
                    log_event("asteroid_shot")
                    score += asteroid.split()
                    pygame.sprite.Sprite.kill(shot)
        for drawing in drawable:
            drawing.draw(screen)
        score_surface = font.render(f"Score: {score}", True, "white")
        x_pos = SCREEN_WIDTH - FONT_MARGIN - score_surface.get_width()
        screen.blit(score_surface, (x_pos, FONT_MARGIN))
        pygame.display.flip()
        dt = timer.tick(60) / 1000
        
if __name__ == "__main__":
    main()
 