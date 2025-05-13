class Jugador:
    """
    Clase que representa a un jugador en el juego Digipymon.
    
    Guarda su nombre, la lista de Digipymons que tiene, cuántos lleva,
    y la cantidad de digicoins disponibles.
    """

    def __init__(self, nombre):
        """
        Constructor del jugador.

        :param nombre: El nombre del jugador que introduce por consola.
        """
        self.nombre = nombre
        self.lista_digipymon = []
        self.cantidad_digipymon = 0
        self.digicoins = 10

    def añadir_digipymon(self, digipymon):
        """
        Añade un digipymon a la lista del jugador.

        :param digipymon: El digipymon que se quiere añadir al equipo.
        """
        self.lista_digipymon.append(digipymon)
        self.cantidad_digipymon += 1

    def consultar_digipymon(self):
        """
        Muestra todos los digipymons que tiene el jugador actualmente.
        """
        print("Tus Digipymon: ")
        for digipymon in self.lista_digipymon:
            print(digipymon)

    def consultar_digicoins(self):
        """
        Muestra cuántos digicoins tiene el jugador.
        """
        print("Tienes ", self.digicoins, " digicoins")
print("Actualizado")