import pygame
import numpy as np 
from pygame.locals import * 
from OpenGL.GL import *
from math import *


def main():
    pygame.init()

    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 3)
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 3)
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)

    pygame.display.set_mode((800, 600), DOUBLEBUF | OPENGL)

    glClearColor(0.1, 0.0, 0.2, 1.0)
    glEnable(GL_DEPTH_TEST)

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

    
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()

