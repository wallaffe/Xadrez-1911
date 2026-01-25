import pygame
import os
import numpy as np

from pecas import Pecas

class Tabuleiro:

    def __init__(self):
        self.board = np.zeros((8, 8))
        self.cores = [pygame.Color("cornflowerblue"), pygame.Color("gray")]
        self.tamanho_quadrado = 700 // 8
        self.pecas = Pecas()

    def desenhar(self, tela):
        for linha in range(8):
            for coluna in range(8):
                cor = self.cores[(linha + coluna) % 2]

                rect1 = pygame.draw.rect(
                    tela, 
                    cor,
                    (coluna * (self.tamanho_quadrado), linha * (self.tamanho_quadrado), self.tamanho_quadrado, self.tamanho_quadrado)
                )

                if linha == 0:
                    self.board[linha, coluna] = coluna
                    name = self.pecas.selecionar(coluna)
                    peca = pygame.image.load(os.path.join("Resources","w" + name + ".png")).convert_alpha()
                    tela.blit(peca, rect1)

                if linha == 1:
                    self.board[linha, coluna] = 8
                    name = self.pecas.selecionar(8)
                    peca = pygame.image.load(os.path.join("Resources","w" + name + ".png")).convert_alpha()
                    tela.blit(peca, rect1)
 
    #def selecionar_peca(self, linha, coluna):
        #peca = pygame.image.load(os.path.join("Resources","wn.png").convert_alpha(), (linha*(700 // 8), coluna*(700 // 8))
        #peca = pygame.transform.scale(peca, (coluna * (700 // 8), linha * (700 // 8)))
        #tela.blit(peca, (linha*(700 // 8), coluna*(700 // 8)))