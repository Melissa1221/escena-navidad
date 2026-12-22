import pygame
import numpy as np 
from pygame.locals import * 
from OpenGL.GL import *
from math import *

vertex_shader = r''''
    #version 330 core
    in vec3 position;
    uniform mat4 projection_matrix;
    uniform mat4 view_matrix;
    uniform mat4 model_matrix;

    void main():
        gl_Position = projection_matrix * view_matrix * model_matrix * vec4(position, 1.0);

'''
fragment_shader = r''''
    #version 330 core
    out vec4 frag_color;

    void main():
        frag_color = vec4(1,1,1,1);
'''

def compile_shader(source, shader_type):
    shader_id = glCreateShader(shader_type)
    glShaderSource(shader_id, source)
    glCompileShader(shader_id)
    if not glGetShaderiv(shader_id, GL_COMPILE_STATUS):
        raise Exception("Shader compilation failed: " + glGetShaderInfoLog(shader_id).decode())
    return shader_id

def create_shader_program(vertex_source, fragment_source):
    program_id = glCreateProgram()
    glAttachShader(program_id, compile_shader(vertex_source, GL_VERTEX_SHADER))
    glAttachShader(program_id, compile_shader(fragment_source, GL_FRAGMENT_SHADER))
    glLinkProgram(program_id)

    if not glGetProgramiv(program_id, GL_LINK_STATUS):
        raise Exception("Shader program linking failed: " + glGetProgramInfoLog(program_id).decode())
    return program_id


def translate_matrix(x, y, z):
    return np.array([[1, 0, 0, x], 
                     [0, 1, 0, y], 
                     [0, 0, 1, z], 
                     [0, 0, 0, 1]], dtype=np.float32)

def scale_matrix(s):
    return np.array([[s, 0, 0, 0], 
                     [0, s, 0, 0], 
                     [0, 0, s, 0], 
                     [0, 0, 0, 1]], dtype=np.float32)

def rotate_matrix(angle):
    c = cos(radians(angle))
    s = sin(radians(angle))
    return np.array([[c, -s, 0, 0], 
                     [s, c, 0, 0], 
                     [0, 0, 1, 0], 
                     [0, 0, 0, 1]], dtype=np.float32)


def perpective_matrix(fov, aspect, near, far):
    d = 1 / tan(radians(fov) / 2)

    b = (far + near)/ (near - far)
    c = (2 * far * near) / (near - far)

    return np.array([[d/aspect, 0, 0, 0],
                     [0, d, 0, 0],
                     [0, 0, b, c],
                     [0, 0, -1, 0]], dtype=np.float32)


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

