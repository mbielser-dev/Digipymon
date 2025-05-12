import random
class listaNombres:
    def __init__(self):
        self.lista_nombres_digipymon = ["Pikablaze", "Charflare", "Squirtbolt", "Bulbasurge", "Vaporeonix",
    "Electrike", "Zubatron", "Geodudeon", "Pidgeotox", "Machox",
    "Eeveevor", "Snorlux", "Turtwigon", "Chikoritox", "Totodilex",
    "Trikor", "Larvitaron", "Torchigon", "Mudkipon", "Surskiton"]
        self.lista_nombres_entrenadores = ["Marcos", "Manu", "Enoc", "David", "Ines", "Oliver", "Robb", 
    "Daniel", "Fran", "Carlota", "Javi", "Luis", "Lamine Yamal", 
    "Lucía", "Martín", "Pablo", "Ana", "Cristina", "José", "Raúl"
]
    
    def obtener_nombre_digipymon(lista_nombres_digipymon):
        nombre_digipymon = random.choice(lista_nombres_digipymon)
        return nombre_digipymon
    
    def obtener_nombre_entrenador(lista_nombres_entrenadores):
        nombre_entrenador = random.choice(lista_nombres_entrenadores)
        return nombre_entrenador

    nombre_aleatorio = obtener_nombre_digipymon()
    print("Nombre aleatorio obtenido:", nombre_aleatorio)