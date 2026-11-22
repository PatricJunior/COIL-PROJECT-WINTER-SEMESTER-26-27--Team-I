import pygame

BOARD_SIZE = 640
SQUARE_SIZE = BOARD_SIZE // 8

LIGHT_COLOR = (240, 217, 181)
DARK_COLOR = (181, 136, 99)


class Board:

    def __init__(self):
        self.board = [
            ["r", "n", "b", "q", "k", "b", "n", "r"],
            ["p"] * 8,
            [None] * 8,
            [None] * 8,
            [None] * 8,
            [None] * 8,
            ["P"] * 8,
            ["R", "N", "B", "Q", "K", "B", "N", "R"]
        ]

    def draw(self, screen):
        for row in range(8):
            for col in range(8):

                color = (
                    LIGHT_COLOR if (row + col) % 2 == 0
                    else DARK_COLOR
                )

                pygame.draw.rect(
                    screen,
                    color,
                    (
                        col * SQUARE_SIZE,
                        row * SQUARE_SIZE,
                        SQUARE_SIZE,
                        SQUARE_SIZE
                    )
                )