import numpy as np

class Pecas:
    pecas = ['torre', 'carlinhos', 'bispo', 'rei', 'rainha', 'bispo', 'carlinhos', 'torre', 'peao']

    def _init_(self):
        self.board = np.zeros((8, 8))  # Exemplo de representação do tabuleiro
        #self.pecas = ['torre', 'carlinhos', 'bispo', 'rei', 'rainha', 'bispo', 'carlinhos', 'torre', 'peao']

    def selecionar(self, linha, coluna):
        self.index = 0
        self.board[0, 0] = 1
       
        return self.board[linha, coluna]
