import pygame
import os
from datetime import datetime

def save_maze(surface):
    os.makedirs("saved_mazes", exist_ok=True)

    filename = datetime.now().strftime("maze_%Y-%m-%d_%H-%M-%S-%f.png")

    path = os.path.join("saved_mazes", filename)

    pygame.image.save(surface, path)

    print(f"Maze saved: {path}")
