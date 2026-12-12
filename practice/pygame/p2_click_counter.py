"""
🟡 MEDIUM · Exercise P2: Click counter
Task: count mouse clicks anywhere in the window, and show the count as text in the middle.

There is NO solution for this one: you write it. The starter code below already runs
(a dark window that you can close). Do the TODOs one at a time and run it after each one.

Run it (terminal in the practice/pygame folder):
    python p2_click_counter.py

Stuck? Ask your AI tutor: "I'm on TODO 1 of practice P2. Give me one hint, not the answer."
"""
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Click Counter")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 72)

clicks = 0
dots = []  # to remember where you clicked

running = True
while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # TODO 1 DONE: mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicks += 1
            dots.append(event.pos)

    # 3. DRAW
    screen.fill((30, 30, 46))

    # TODO 2 DONE: show text in middle
    text = font.render(f"Clicks: {clicks}", True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))

    # TODO 3 DONE: draw circle where you clicked
    for x, y in dots:
        pygame.draw.circle(screen, (255, 200, 0), (x, y), 10)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()