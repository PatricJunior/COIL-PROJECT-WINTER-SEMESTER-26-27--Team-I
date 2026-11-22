
import pygame
from pathlib import Path
from board import SQUARE_SIZE


class Pieces:

    def __init__(self):
        self.images = {}

        piece_names = {
            "K": "king",
            "Q": "queen",
            "R": "rook",
            "B": "bishop",
            "N": "knight",
            "P": "pawn"
        }

        image_folder = (
            Path(__file__).resolve().parent / "assets" / "pieces"
        )

        for symbol, name in piece_names.items():
            for color in ["white", "black"]:

                filename = f"{color}-{name}.png"
                path = image_folder / filename

                image = pygame.image.load(
                    str(path)
                ).convert_alpha()

                image = pygame.transform.smoothscale(
                    image,
                    (SQUARE_SIZE, SQUARE_SIZE)
                )

                key = (
                    symbol if color == "white"
                    else symbol.lower()
                )

                self.images[key] = image

    def draw(self, screen, board):

        for row in range(8):
            for col in range(8):

                piece = board[row][col]

                if piece is not None:

                    image = self.images[piece]

                    screen.blit(
                        image,
                        (
                            col * SQUARE_SIZE,
                            row * SQUARE_SIZE
                        )
                    )
