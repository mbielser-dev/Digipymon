class Enemigo:
    """
    Clase que representa a un enemigo en el juego.
    Cada enemigo tiene un nombre, una lista de Digipymons que le pertenecen
    y una cantidad que indica cuántos Digipymons tiene.
    """

    def __init__(self, nombre):
        """
        Constructor que crea un nuevo enemigo con su nombre.
        También inicializa su lista de Digipymons como vacía y su contador en cero.

        Parámetros:
        nombre (str): Nombre del enemigo.
        """
        self.nombre = nombre
        self.lista_digipymons = []
        self.cantidad_digipymon = 0

    def añadir_digipymon(self, digipymon):
        """
        Añade un Digipymon a la lista del enemigo y actualiza la cantidad total.

        Parámetros:
        digipymon (str): Nombre o instancia del Digipymon a añadir.
        """
        self.lista_digipymons.append(digipymon)
        self.cantidad_digipymon += 1
