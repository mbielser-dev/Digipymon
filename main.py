import random
import time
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

#Funcion para consultar tus digipymons
def consultar_digipymon(Jugador):
        if Jugador.lista_digipymon:  
            print("\nTus Digipymons:")
            for digipymon in jugador.lista_digipymon:
                print(digipymon)
        else:
            print("\nAún no tienes Digipymons.")

#Funcion para consultar inventario
def consultar_inventario(inventario):
    def consultar_inventario(inventario):
        if inventario.objetos:  
            print("\nTu inventario:")
            for nombre, cantidad in inventario.objetos.items():
                print(f"{nombre}: {cantidad}")
        else:
            print("\nTu inventario está vacío.")
#Funcion para generar digipymons aleatorios (funciona)
def generar_digipymon_aleatorio():
    lista_nombre = ListaNombres()
    nombre = lista_nombre.obtener_nombre_digipymon()
    vida_aleatoria = random.randint(10, 20)
    ataque_aleatorio = random.randint(1, 10)
    nivel_aleatorio = random.randint(1, 3)
    tipo_aleatorio = random.choice(["fuego", "agua", "planta"])

    print("Este va a ser tu compañero en esta aventura")
    digipymon_aleatorio = Digipymon(nombre, vida_aleatoria, ataque_aleatorio, tipo_aleatorio, nivel_aleatorio)
    return digipymon_aleatorio
generar = generar_digipymon_aleatorio()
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
menu_juego = menu()
print(menu_juego)

#Funcion buscar_digipymon(funciona)
def buscar_digipymon(jugador: Jugador, inventario: Inventario):
    if jugador.cantidad_digipymon >= 6:
        print("Espacio insuficiente")
        return None
    digipymon_aleatorio = generar_digipymon_aleatorio()
    print(f"Has encontrado un {digipymon_aleatorio.nombre}")
    probabilidad_de_captura = 100 - (digipymon_aleatorio.nivel * 10)
    print(f"La probabilidad de captura de este digipymon es del {probabilidad_de_captura}%")
    
    salir = False
    while (salir == False):
        capturar_digipymon = int(input("Pulsa 1 para intentar capturarlo. Pulsa 2 para huir"))
        if capturar_digipymon == 1:
            if inventario.objetos.get("Digipyball", 1) > 0:
                inventario.usar_objeto("Digipyball")
                if random.randint(1, 100) <= probabilidad_de_captura:
                    print(f"Has capturado a {digipymon_aleatorio.nombre}")
                    jugador.añadir_digipymon(digipymon_aleatorio)
                    salir = True
                else:
                    print(f"No has conseguido capturar a {digipymon_aleatorio.nombre}")
            else:
                print(f"No tienes digipyballs para poder capturar a {digipymon_aleatorio.nombre}")
        elif capturar_digipymon == 2:
            print("Has huido")
            salir = True
        else:
            print("Indica una opción válida")


# Función que genera un combate jugador vs enemigo
def combate(jugador, enemigo):
# Generamos un nombre aleatorio para el enemigo
    nombre_enemigo = ListaNombres().obtener_nombre_entrenador()
    enemigo.nombre = nombre_enemigo
    print("\nHa empezado un combate contra " + nombre_enemigo)
    time.sleep(2)

 # Comprobamos si todos los digipymons del jugador están sin vida
    todos_sin_vida = all(digipymon.vida == 0 for digipymon in jugador.lista_digipymon)
    if todos_sin_vida:
        print("Todos tus Digipymons están debilitados... No puedes combatir.")
        time.sleep(2)
        return
    salir = True
    
    while salir:
        opcion = input("¿Quieres 'pelear' o 'huir'? Escribe tu elección: ")

        if opcion == "huir":
            jugador.digicoins = max(jugador.digicoins - 1, 0)
            print("Has huido del combate. Pierdes 1 digicoin.")
            time.sleep(2)
            return
        elif opcion == "pelear":
            print("Empieza el combate")
            salir = False  # Salimos del bucle y continúa el combate
        else:
            print("Opción no válida. Por favor, escribe 'pelear' o 'huir'.")


# Se generan los Digipymons del enemigo según la cantidad del jugador
    for _ in range(jugador.cantidad_digipymon):
        digipymon_aleatorio = generar_digipymon_aleatorio()
        enemigo.añadir_digipymon(digipymon_aleatorio)

    victorias = 0
    derrotas = 0

# Combate uno a uno entre los Digipymons del jugador y del enemigo
    for orden_combate in range(jugador.cantidad_digipymon):
        digipymon_jugador = jugador.lista_digipymon[orden_combate]
        digipymon_rival = enemigo.lista_digipymon[orden_combate]

        print(f"\El enemigo lanza a {digipymon_rival.nombre}")
        time.sleep(2)

       # Decidir el resultado del combate y mira si tu digipymon tiene o no vida
        print(f"\n{digipymon_jugador.nombre} vs {digipymon_rival.nombre}")
        time.sleep(1)

        if digipymon_jugador.vida == 0:
                print(f"{digipymon_jugador.nombre} no puede luchar... Tiene 0 de vida.")
                derrotas += 1
                time.sleep(1)

        elif digipymon_jugador.ataque > digipymon_rival.ataque:
                victorias += 1
                daño = digipymon_rival.ataque
                digipymon_jugador.vida -= daño
                if digipymon_jugador.vida < 0:
                    digipymon_jugador.vida = 0
                print(f"¡Victoria! {digipymon_jugador.nombre} vence pero pierde {daño} de vida.")
                time.sleep(2)

        elif digipymon_rival.ataque >= digipymon_jugador.ataque:
                derrotas += 1
                daño = digipymon_rival.ataque - digipymon_jugador.ataque
                digipymon_jugador.vida -= daño
                if digipymon_jugador.vida < 0:
                    digipymon_jugador.vida = 0
                print(f"{digipymon_jugador.nombre} ha sido derrotado y pierde {daño} de vida.")
                time.sleep(2)

             # Resultado final de la batalla
        if victorias > derrotas:
                ganancia = victorias  # 1 digicoin por victoria
                jugador.digicoins += ganancia
                print(f"\n¡Has ganado la batalla! Obtienes {ganancia} digicoins.")
        elif derrotas > victorias:
                perdida = derrotas  # - 1 digicoin por derrota
                jugador.digicoins = max(jugador.digicoins - perdida, 0)
                print(f"\nHas perdido la batalla. Pierdes {perdida} digicoins.")
        else:
                print("\nLa batalla terminó en empate. No ganas ni pierdes digicoins.")
#Funcion tienda ()
def digishop(jugador : Jugador, inventario : Inventario):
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

    salir_tienda = False
    while(salir_tienda == False):
        opcion_compra = int(input("Elige un objeto para comprar"))
        if opcion_compra == 1 and jugador.digicoins >= 5:
            print("Has comprado un digipyball")
            jugador.digicoins - 5
            inventario.añadir_objeto("Digipyball")
            jugador.consultar_digicoins
        elif opcion_compra == 2 and jugador.digicoins >= 5:
            print("Has comprado una pocion de vida")
            jugador.digicoins - 5
            inventario.añadir_objeto("Pocion de vida")
            jugador.consultar_digicoins
        elif opcion_compra == 3 and jugador.digicoins >= 5:
            print("Has comprado un anabolizante")
            jugador.digicoins - 5
            inventario.añadir_objeto("Anabolizante")
            jugador.consultar_digicoins
        elif opcion_compra == 4 and jugador.digicoins >= 10:
            print("Has comprado una super digipyball")
            jugador.digicoins - 10
            inventario.añadir_objeto("Super digipyball")
            jugador.consultar_digicoins
        elif opcion_compra == 5 and jugador.digicoins >= 15:
            print("Has comprado una semilla del ermitaño")
            jugador.digicoins - 15
            inventario.añadir_objeto("Semilla del ermitaño")
            jugador.consultar_digicoins
        elif opcion_compra == 6:
            print("Hasta pronto")
            salir_tienda = True
        else:
            print("Introduce una opcion valida loquete")


#Empieza el bucle del juego
salir_bucle = False
while(salir_bucle == False):
    opcion = int(input("Elige una opción: "))
    print(menu_juego)
    if opcion == 1:
        buscar_digipymon(jugador, inventario)
        print(menu_juego)
    """
    if opcion == 2:
        #Funcion combate
    """
    if opcion == 3:
        #Funcion digishop
        digishop(jugador, inventario)
        print(menu_juego)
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
