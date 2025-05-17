import random

class ListaNombres:
    """
    Clase que guarda dos listas de nombres: una para Digipymons y otra para entrenadores.
    Sirve para obtener un nombre aleatorio de cada lista cuando se necesite crear un personaje o criatura nueva.
    """

    def __init__(self):
        """
        Constructor por defecto. Inicializa las listas con 20 nombres inventados.
        No recibe parámetros porque ya trae las listas preparadas.
        """
        self.lista_nombres_digipymon = [
            "Pikablaze", "Charflare", "Squirtbolt", "Bulbasurge", "Vaporeonix",
            "Electrike", "Zubatron", "Geodudeon", "Pidgeotox", "Machox",
            "Eeveevor", "Snorlux", "Turtwigon", "Chikoritox", "Totodilex",
            "Trikor", "Larvitaron", "Torchigon", "Mudkipon", "Surskiton"
        ]
        self.lista_nombres_entrenadores = [
            "Lucía", "Manu", "Enoc", "David", "Ines", "Oliver", "Robb",
            "Daniel", "Fran", "Carlota", "Javi", "Luis", "Lamine Yamal",
            "Marcos", "Martín", "Pablo", "Ana", "Cristina", "José", "Raúl"
        ]

    def obtener_nombre_digipymon(self):
        """
        Devuelve un nombre aleatorio de la lista de Digipymons.
        Ideal para cuando se genera uno nuevo en el juego.
        """
        return random.choice(self.lista_nombres_digipymon)

    def obtener_nombre_entrenador(self):
        """
        Devuelve un nombre aleatorio de la lista de entrenadores.
        Se puede usar al crear un nuevo rival o personaje.
        """
        return random.choice(self.lista_nombres_entrenadores)
