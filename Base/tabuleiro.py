import pygame
import os

class Tabuleiro:
    def __init__(self):
        self.tamanho_quadrado = 640 // 8 
        self.cores = [pygame.Color("cornflowerblue"), pygame.Color("gray")]
        self.imagens = {}
        # matriz inicial o jogo, acho que irei utilizar matriz que é melhor, talvez use
        # numpy
        self.grade = [
            ["br", "bn", "bb", "bq", "bk", "bb", "bn", "br"],
            ["bp", "bp", "bp", "bp", "bp", "bp", "bp", "bp"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["wp", "wp", "wp", "wp", "wp", "wp", "wp", "wp"],
            ["wr", "wn", "wb", "wq", "wk", "wb", "wn", "wr"],
        ]
        
        self.carregar_imagens()

    def carregar_imagens(self):
        pecas = ['wp', 'wr', 'wn', 'wb', 'wq', 'wk', 'bp', 'br', 'bn', 'bb', 'bq', 'bk']
        margem = 15 #
        tamanho_peca = self.tamanho_quadrado - margem
        
        for peca in pecas:
            caminho = os.path.join("Resources", f"{peca}.png")
            # convert_alpha()
            imagem = pygame.image.load(caminho).convert_alpha() 
            self.imagens[peca] = pygame.transform.scale(imagem, (tamanho_peca, tamanho_peca))

    def desenhar(self, tela):
        margem = 15
        offset = margem // 2 # deslocamento para centralizar a peça no quadrado

        for linha in range(8):
            for coluna in range(8):
                # desenha o quadradao
                cor = self.cores[(linha + coluna) % 2]
                pygame.draw.rect(
                    tela, 
                    cor,
                    (coluna * self.tamanho_quadrado, linha * self.tamanho_quadrado, self.tamanho_quadrado, self.tamanho_quadrado)
                )
                # depois desenhamos a peça por cima, se houver uma naquela posição
                peca = self.grade[linha][coluna]
                if peca != "--":
                    pos_x = (coluna * self.tamanho_quadrado) + offset
                    pos_y = (linha * self.tamanho_quadrado) + offset
                    tela.blit(self.imagens[peca], (pos_x, pos_y))