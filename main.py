import random
from digipymon import Digipymon
from lista_nombres import ListaNombres
from enemigo import Enemigo
from jugador import Jugador
from inventario import Inventario
#Version preAlfa 0.25
#Clase main
print("Bienvenido al juego de digipymon")
print("Introduce tu nombre de jugador")
nombre = str(input())
jugador = Jugador(nombre)
inventario = Inventario()
print("Bienvenido a este maravilloso juego " + str(nombre))
print("Lore... si o no")
print("Este va a ser tu compañero en esta aventura")

#Funcion para generar digipymons aleatorios (funciona)
def generar_digipymon_aletorio():
    lista_nombre = ListaNombres()
    nombre = lista_nombre.obtener_nombre_digipymon()
    vida_aleatoria = random.randint(10, 20)
    ataque_aleatorio = random.randint(1, 10)
    nivel_aleatorio = random.randint(1, 3)
    tipo_aleatorio = random.choice(["fuego", "agua", "planta"])

    digipymon_aleatorio = Digipymon(nombre, vida_aleatoria, ataque_aleatorio, tipo_aleatorio, nivel_aleatorio)
    return digipymon_aleatorio
generar = generar_digipymon_aletorio()
print(generar)


#Función menú que imprime el juego(funciona)
def menu():
    print("-----Menú-----")
    print("Pulsa 1 para buscar un Digipymon")
    print("Pulsa 2 para luchar contra un entrenador")
    print("pulsa 3 para ir a la tienda")
    print("Pulsa 4 para usar un objeto")
    print("Pulsa 5 para consultar el inventario")
    print("Pulsa 6 para consultar digipymons")
    print("Pulsa 7 para salir del juego")

#Funcion buscar_digipymon 
def buscar_digipymon(jugador: Jugador, inventario: Inventario):
    if jugador.cantidad_digipymon >= 6:
        print("Espacio insuficiente")
        return None
    
    Digipymon = generar_digipymon_aletorio()
    print(f"Has encontrado un {Digipymon.nombre}")
    probabilidad_de_captura = 100 - (Digipymon.nivel * 10)
    print(f"La probabilidad de captura de este digipymon es del {probabilidad_de_captura}%")
    
    salir = False
    while (salir == False):
        capturar_digipymon = int(input("Pulsa 1 para intentar capturarlo. Pulsa 2 para huir"))
        if capturar_digipymon == 1:
            if inventario.objetos.get("Digipyball", 0) > 0:
                inventario.usar_objeto("Digipyball")
                if random.randint(1, 100) <= probabilidad_de_captura:
                    print(f"Has capturado a {Digipymon.nombre}")
                    jugador.añadir_digipymon(Digipymon)
                    salir = True
                else:
                    print(f"No has conseguido capturar a {Digipymon.nombre}")
            else:
                print(f"No tienes digipyballs para poder capturar a {Digipymon.nombre}")
        elif capturar_digipymon == 2:
            print("Has huido")
            salir = True
        else:
            print("Indica una opción válida")

"""
#Funcion donde empieza un combate
def combate():
    enemigo = ListaNombres.obtener_nombre_entrenador()
    print("Vas a enfrentarte a: " + str(enemigo))
    if enemigo 
"""


#Funcion tienda para comprar cualquiero objeto si tienes dinero
def digishop(jugador : Jugador, inventario : Inventario):
    jugador.consultar_digicoins()
    print("")
    print("Bienvenido a la digishop") 
    print("¿Qué desea?")
    print("---objetos comunes---")
    print("1. Digipyballs: 5 digicoins -> Con este objeto podrás capturar a los digipymons que te vayas encontrando en tu aventura")
    print("2. Pocion de vida: 5 digicoins -> Con este objeto podrás curarte 5 puntos de vida")
    print("3. Anabolizante: 5 digicoins -> Con este objeto aumentara tu daño de ataque en 5 puntos")
    print("---Objetos míticos---")
    print("4. Super digipyball: 10 digicoins -> Con este objeto podrás capturar a CUALQUIER digipymon, da igual el nivel")
    print("5. Semilla del ermitaño: 15 digicoins -> Con este objeto podrás restaurar la vida que te falte")
    print("6. para salir de la tienda")

    #Bucle en la tienda para comprar objetos, que te resta el dinero y te comprueba el dinero que tienes una vez añadido el objeto a tu inventario
    salir_tienda = False
    while(salir_tienda == False):
        opcion_compra = int(input("Elige un objeto para comprar"))
        if opcion_compra == 1 and jugador.digicoins >= 5:
            print("Has comprado un digipyball")
            jugador.digicoins -= 5
            inventario.añadir_objeto("Digipyball", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 2 and jugador.digicoins >= 5:
            print("Has comprado una pocion de vida")
            jugador.digicoins =- 5
            inventario.añadir_objeto("Pocion de vida", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 3 and jugador.digicoins >= 5:
            print("Has comprado un anabolizante")
            jugador.digicoins =- 5
            inventario.añadir_objeto("Anabolizante", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 4 and jugador.digicoins >= 10:
            print("Has comprado una super digipyball")
            jugador.digicoins -= 10
            inventario.añadir_objeto("Super digipyball", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 5 and jugador.digicoins >= 15:
            print("Has comprado una semilla del ermitaño")
            jugador.digicoins -= 15
            inventario.añadir_objeto("Semilla del ermitaño", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 6:
            print("Hasta pronto")
            salir_tienda = True
        else:
            print("No tienes un duro o no has introducido una opcion correcta")

#Funcion de usar objeto
def usar_objeto(jugador: Jugador, inventario: Inventario):
    if not inventario.objetos:
        print("Tu inventario está vacío")
        return
    
    consultar_inventario(inventario)
    usar_item = input("Que objeto quieres usar? ").strip()
    if usar_item not in inventario.objetos:
        print("Este objeto no está en tu inventario")
        return
    
    if usar_item in ["Digipyball", "Super_digipyball"]:
        print("No puedes usar una digipyball")
        return
    
    consultar_digipymon(jugador)
    usar_digipymon = str(input("Elige un digipymon para asignarle un objeto ")).strip()
    seleccionar_digipymon = next((digipymon for digipymon in jugador.lista_digipymon if digipymon.nombre == usar_digipymon), None)
    if not seleccionar_digipymon:
        print("No tienes ningun digipymon para poder usar un objeto en el")
        return
    digipymon = Digipymon()
    if usar_item == "Pocion de vida":
        seleccionar_digipymon(digipymon.vida) += 5
        print(f"Has usado una pocion en {seleccionar_digipymon(digipymon.nombre)}. Vida actual: {seleccionar_digipymon(digipymon.vida)}")
    elif usar_item == "Anabolizante":
        seleccionar_digipymon(digipymon.ataque) += 5
        print(f"Has usado un anabolizante en {seleccionar_digipymon(digipymon.nombre)}. Daño de ataque: {seleccionar_digipymon(digipymon.ataque)}")
    elif usar_item == "Semilla del ermitaño":
        seleccionar_digipymon(digipymon.vida) += 1

    


#Funcion para consultar tus digipymons
def consultar_digipymon(jugador: Jugador):
        if jugador.lista_digipymon:  
            print("\nTus Digipymons:")
            for digipymon in jugador.lista_digipymon:
                print(digipymon)
        else:
            print("\nAún no tienes Digipymons.")


#Funcion para consultar inventario
def consultar_inventario(inventario: Inventario):
        if inventario.objetos:
            print("\nTu inventario:")
            for nombre, cantidad in inventario.objetos.items():
                print(f"{nombre}: {cantidad}")
        else:
            print("\nTu inventario está vacío.")
#Empieza el bucle del juego
salir_bucle = False
while(salir_bucle == False):
    menu()
    opcion = int(input("Elige una opción: "))
    if opcion == 1:
        buscar_digipymon(jugador, inventario)

    """
    if opcion == 2:
        #Funcion combate
    """
    if opcion == 3:
        #Funcion digishop
        digishop(jugador, inventario)
"""
    if opcion == 4:
        #Funcion usar objeto
    if opcion == 5:
        #Funcion para consultar inventario
    if opcion == 6:
        #FUncion para consultar digipymon
    if opcion == 7:
        print("Gracias por jugar")
        salir_bucle = True
    else:
        print("Error, inserta una opción correcta")
"""
