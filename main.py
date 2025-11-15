import pygame
import random

# ==== Settings ====
WIDTH, HEIGHT = 320, 240          # ST7789 resolution
TARGET_FPS = 60                   # You can change to 30, 45, etc.
LOGO_SIZE = 40                    # Square size of the moving object
SPEED = 120                       # Pixels per second

def main():
    pygame.init()
    pygame.mouse.set_visible(False)
    pygame.display.set_caption("Pygame Raspiberry Pi Demo")

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    
    # Initial random position (inside screen bounds)
    x = random.randint(0, WIDTH - LOGO_SIZE)
    y = random.randint(0, HEIGHT - LOGO_SIZE)
    
    # Random direction
    vel_x = SPEED * (1 if random.random() < 0.5 else -1)
    vel_y = SPEED * (1 if random.random() < 0.5 else -1)
    
    # Random initial color
    color = random_color()
    
    running = True
    while running:
        dt = clock.tick(TARGET_FPS) / 1000.0      # Delta time in seconds
        fps = clock.get_fps()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # === Update position ===
        x += vel_x * dt
        y += vel_y * dt

        # === Collision with walls ===
        bounced = False

        if x <= 0:
            x = 0
            vel_x *= -1
            bounced = True

        if x + LOGO_SIZE >= WIDTH:
            x = WIDTH - LOGO_SIZE
            vel_x *= -1
            bounced = True

        if y <= 0:
            y = 0
            vel_y *= -1
            bounced = True

        if y + LOGO_SIZE >= HEIGHT:
            y = HEIGHT - LOGO_SIZE
            vel_y *= -1
            bounced = True

        # Change color when bouncing (like real DVD screensavers)
        if bounced:
            color = random_color()

        # === Draw ===
        screen.fill((10, 10, 10))                               # Background
        pygame.draw.rect(screen, color, (x, y, LOGO_SIZE, LOGO_SIZE))

        # FPS meter (drawn in white)
        draw_text(screen, f"FPS: {fps:.1f}", 5, 5)
        draw_text(screen, f"Target: {TARGET_FPS}", 5, 28)

        pygame.display.flip()

    pygame.quit()


# === Utility functions ===
def random_color():
    """Returns a bright random color."""
    return (
        random.randint(50, 255),
        random.randint(50, 255),
        random.randint(50, 255),
    )


def draw_text(surface, text, x, y):
    font = pygame.font.SysFont(None, 24)
    t = font.render(text, True, (255, 255, 255))
    surface.blit(t, (x, y))


if __name__ == "__main__":
    main()