import pygame

from pecas import Pecas

class Tabuleiro:
    cores = [pygame.Color("cornflowerblue"), pygame.Color("gray")]
    tamanho_quadrado = 0

    def _init_(self):
        #Tabuleiro.cores = [pygame.Color("cornflowerblue"), pygame.Color("gray")]
        Tabuleiro.tamanho_quadrado = 700 // 8
        self.pecas = Pecas()

    def desenhar(self, tela):
        for linha in range(8):
            for coluna in range(8):
                cor = Tabuleiro.cores[(linha + coluna) % 2]
                pygame.draw.rect(
                    tela, 
                    cor,
                    (coluna * (700 // 8), linha * (700 // 8), 700 // 8, 700 // 8)
                )