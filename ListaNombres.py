import random
class listaNombres:
    def __init__(self, digipymon, entrenadores):
        self.lista_nombres_digipymon = digipymon ["Pikablaze", "Charflare", "Squirtbolt", "Bulbasurge", "Vaporeonix",
    "Electrike", "Zubatron", "Geodudeon", "Pidgeotox", "Machox",
    "Eeveevor", "Snorlux", "Turtwigon", "Chikoritox", "Totodilex",
    "Trikor", "Larvitaron", "Torchigon", "Mudkipon", "Surskiton"]
        self.lista_nombres_entrenadores = entrenadores ["Marcos", "Manu", "Enoc", "David", "Ines", "Oliver", "Robb", 
    "Daniel", "Fran", "Carlota", "Javi", "Luis", "Lamine Yamal", 
    "Lucía", "Martín", "Pablo", "Ana", "Cristina", "José", "Raúl"
]
    
    def obtener_nombre_digipymon(lista_nombres_digipymon):
        nombre = random.choice(lista_nombres_digipymon)
        return nombre


    nombre_aleatorio = obtener_nombre_digipymon()
    print("Nombre aleatorio obtenido:", nombre_aleatorio)