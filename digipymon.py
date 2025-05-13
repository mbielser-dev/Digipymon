class Digipymon:
    """
    Clase que representa un Digipymon, que es básicamente un monstruo del juego.

    Cada Digipymon tiene nombre, vida, ataque, tipo (como fuego, agua, planta) y nivel.
    """

    def __init__(self, nombre, vida, ataque, tipo, nivel):
        """
        Constructor que crea un nuevo Digipymon con todas sus características.

        :param nombre: Nombre del Digipymon (str).
        :param vida: Vida que tiene el Digipymon (int).
        :param ataque: Poder de ataque del Digipymon (int).
        :param tipo: Tipo elemental del Digipymon (str).
        :param nivel: Nivel del Digipymon (int).
        """
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque
        self.tipo = tipo
        self.nivel = nivel

    def __str__(self):
        """
        Devuelve una descripción en texto del Digipymon.

        :return: Cadena con todos los atributos del Digipymon.
        """
        return f"nombre: {self.nombre}, vida: {self.vida}, ataque: {self.ataque}, tipo: {self.tipo}, nivel: {self.nivel}"
