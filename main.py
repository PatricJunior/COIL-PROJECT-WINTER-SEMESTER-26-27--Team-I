
import pygame
from board import Board, BOARD_SIZE
from pieces import Pieces

pygame.init()

screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE))
pygame.display.set_caption("COIL Chess Game - Team I")

clock = pygame.time.Clock()

board = Board()
pieces = Pieces()

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    board.draw(screen)
    pieces.draw(screen, board.board)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
