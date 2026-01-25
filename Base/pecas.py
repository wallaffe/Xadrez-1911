import numpy as np

class Pecas:
    def __init__(self):
        self.pecas = ['r', 'b', 'n', 'k', 'q', 'n', 'b', 'r', 'p']

    def selecionar(self, coluna):
        return self.pecas[coluna]
