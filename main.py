import pygame

# COLORS
BACKGROUND = (10, 10, 10)
HEADER = (30, 30, 30)
TAB_BORDER = (74, 74, 74)
ACCENT_ONE = (217, 155, 0)
ACCENT_TWO = (26, 95, 180)

WIDTH, HEIGHT = (1920, 1080)


class CommandLine:
    def __init__(self):
        self.pos = (0, HEIGHT - 200)
        self.size = (WIDTH, 40)
        self.borderWidth = 2
        self.state = "LIVE"
        self.input = "qwertyuiopasdfghjkllzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM"
        self.renderText = font.render(f"{self.state}>  {self.input}", True, ACCENT_ONE)
        self.textRect = self.renderText.get_rect(midleft=(self.pos[0] + 10, self.pos[1] + self.size[1] / 2 - 2))
        
        
    def draw(self):
        pygame.draw.rect(screen, TAB_BORDER, pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1]))
        pygame.draw.rect(screen, HEADER, pygame.Rect(self.pos[0] + self.borderWidth, self.pos[1] + self.borderWidth, self.size[0] - 2 * self.borderWidth, self.size[1] - 2 * self.borderWidth))
        screen.blit(self.renderText, self.textRect)


pygame.init()
pygame.font.init()


screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
font = pygame.font.SysFont("tahoma", 24)

cmd = CommandLine()

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False



    screen.fill(BACKGROUND)

    cmd.draw()

    pygame.display.flip()


    clock.tick(60)

pygame.quit()