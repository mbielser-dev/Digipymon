class Enemigo:
    """
    Clase que representa a un enemigo (entrenador) en el juego

    Basicamente como la clase jugador, el enemigo tiene sus digipymons y los usa para pelearse con el jugador
    """
    def __init__(self, nombre):
        """
        Constructor del enemigo:

        :param nombre: El nombre del enemigo que se elige de forma aleatoria 
        """
        self.nombre = nombre
        self.lista_digipymons = []
        self.cantidad_digipymon = 0

    def añadir_digipymon(self, digipymon):
        """
        Añade un digipymon a la lista del enemigo.

        :param digipymon: El digipymon que se quiere añadir a la lista de combate.
        """
        self.lista_digipymons.append(digipymon)
        self.cantidad_digipymon += 1