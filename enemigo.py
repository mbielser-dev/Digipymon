class Enemigo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.lista_digipymons = []
        self.cantidad_digipymon = 0

    def añadir_digipymon(self, digipymon):
        self.lista_digipymons.append(digipymon)
        self.cantidad_digipymon += 1