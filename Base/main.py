import pygame 
import os
from tabuleiro import Tabuleiro
from pecas import Pecas

class Main:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((700, 700))
        pygame.display.set_caption("Xadrez 1911")
        self.relogio = pygame.time.Clock()
        self.tabuleiro = Tabuleiro()

    def executar(self):
        rodando = True
        while rodando:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    rodando = False

            self.tabuleiro.desenhar(self.tela)
            
            pygame.display.flip()
            self.relogio.tick(60)

        pygame.quit()

index = Main()
index.executar()

#teste = Pecas()
