import random
import time
from digipymon import Digipymon
from lista_nombres import ListaNombres
from enemigo import Enemigo
from jugador import Jugador
from inventario import Inventario
#Versión preAlfa 0.30
#Función para generar un digipymon con atributos aleatorios
def generar_digipymon_aleatorio():
    lista_nombre = ListaNombres() #Iniciamos la clase ListaNombre en el variable lista_nombre
    nombre = lista_nombre.obtener_nombre_digipymon() #Pillamos un nombre de la clase lista_nombre y se lo añadimos a la variable nombre
    vida_aleatoria = random.randint(10, 20) #Asignamos la vida aleatoriamente de 10 a 20 de nuestro digipymon
    ataque_aleatorio = random.randint(1, 10) #Lo mismo pero con el ataque
    nivel_aleatorio = random.randint(1, 3) #Lo mismo pero con el nivel
    tipo_aleatorio = random.choice(["fuego", "agua", "planta"]) #Lo mismo pero ahora con el tipo

    #Le asignamos en la variable digipymon_aleatorio todas las variables antes creadas de la clase Digipymon
    digipymon_aleatorio = Digipymon(nombre, vida_aleatoria, ataque_aleatorio, tipo_aleatorio, nivel_aleatorio)
    return digipymon_aleatorio

#Función menú que imprime el juego
def menu():
    print("-----Menú-----")
    print("Pulsa 1 para buscar un Digipymon")
    print("Pulsa 2 para luchar contra un entrenador")
    print("pulsa 3 para ir a la tienda")
    print("Pulsa 4 para usar un objeto")
    print("Pulsa 5 para consultar el inventario")
    print("Pulsa 6 para consultar digipymons")
    print("Pulsa 7 para salir del juego")

#Función buscar_digipymon que nos permite capturar a un digipymon dependiendo de si tenemos digipyballs o suerte con el porcentaje
def buscar_digipymon(jugador: Jugador, inventario: Inventario):
    if jugador.cantidad_digipymon >= 6: #Si el jugador tiene mas de 6 digipymons, no le dejamos seguir con la busqueda
        print("Espacio insuficiente")
        return None
    print("\nTe adentras en el bosque místico de Luminara, donde se dice que criaturas únicas habitan entre los árboles...")
    time.sleep(1)
    digipymon = generar_digipymon_aleatorio() #Llamamos a la funcion antes creada y se la asignamos a la variable digipymon para que nos genere un digipymon
    print(f"De repente, un {digipymon.nombre} salvaje aparece frente a ti")
    probabilidad_de_captura = 100 - (digipymon.nivel * 10) #Calculamos la probabilidad de captura y se la enseñamos
    print(f"La probabilidad de captura de este digipymon es del {probabilidad_de_captura}%")
    
    #Creamos un bucle por si quiere capturar o huir
    salir = False
    while (salir == False):
        capturar_digipymon = int(input("Pulsa 1 para intentar capturarlo. Pulsa 2 para huir"))
        if capturar_digipymon == 1:
            #Aqui usamos una Super digipyball que tiene que tener antes comprada en la tienda y que este en el inventario para que la use (la Super digipyball tiene un 100% de probabilidad de captura)
            if inventario.objetos.get("Super digipyball", 0) > 0:
                inventario.usar_objeto("Super digipyball")
                print("Lanzas una Super digipyball brillante y poderosa...")
                time.sleep(1)
                print(f"Has capturado a {digipymon.nombre}")
                jugador.añadir_digipymon(digipymon)
                salir = True
            #Hacemos lo mismo que con la Super digipyball pero esta vez con una digipyball normal y le asignamos una probabilidad de captura
            elif inventario.objetos.get("Digipyball", 0) > 0:
                inventario.usar_objeto("Digipyball")
                print("Lanzas una Digipyball con precisión...")
                time.sleep = (1)
                if random.randint(1, 100) <= probabilidad_de_captura:
                    print(f"Has capturado a {digipymon.nombre}")
                    jugador.añadir_digipymon(digipymon)
                    salir = True
                else:
                    print(f"Has fallado y no has podido capturar a {digipymon.nombre}")
            else:
                print(f"No tienes digipyballs o super digipyballs para poder capturar a {digipymon.nombre}")
        elif capturar_digipymon == 2:
            time.sleep = (2)
            print("Has huido sin problemas")
            salir = True
        else:
            ("Indica una opcion valida")

# Función que genera un combate jugador vs enemigo (entrenador)
def combate(jugador, enemigo):
# Generamos un nombre aleatorio para el enemigo
    nombre_enemigo = ListaNombres().obtener_nombre_entrenador()
    enemigo.nombre = nombre_enemigo
    print(f"\nUn entrenador llamado {nombre_enemigo} te desafía a un combate")
    time.sleep(2)

 # Comprobamos si todos los digipymons del jugador están sin vida
    todos_sin_vida = all(digipymon.vida == 0 for digipymon in jugador.lista_digipymon)
    if todos_sin_vida:
        print("Todos tus Digipymons están debilitados... No puedes combatir. Necesitas descansar y curarlos")
        time.sleep(2)
        return
    salir = True
    
    while salir:
        opcion = input("¿Quieres pelear o huir? Escribe tu elección: ")

        if opcion == "huir":
            jugador.digicoins = max(jugador.digicoins - 1, 0)
            print("Decides huir para salvarte esta vez. Pierdes 1 digicoin por la vergüenza")
            time.sleep(2)
            return
        elif opcion == "pelear":
            print("Empieza el combate")
            salir = False  # Salimos del bucle y continúa el combate
        else:
            print("Opción no válida. Por favor, escribe 'pelear' o 'huir'")

# Reiniciar lista y contador de digipymons del enemigo
    enemigo.lista_digipymons = []
    enemigo.cantidad_digipymon = 0

# Se generan los Digipymons del enemigo según la cantidad del jugador
    for _ in range(jugador.cantidad_digipymon):
        digipymon_aleatorio = generar_digipymon_aleatorio()
        enemigo.añadir_digipymon(digipymon_aleatorio)

    victorias = 0
    derrotas = 0

# Combate uno a uno entre los Digipymons del jugador y del enemigo
    for orden_combate in range(jugador.cantidad_digipymon):
        digipymon_jugador = jugador.lista_digipymon[orden_combate]
        digipymon_rival = enemigo.lista_digipymons[orden_combate]

        print(f"\nEl enemigo lanza a {digipymon_rival.nombre}")
        time.sleep(2)

       # Decidir el resultado del combate y mira si tu digipymon tiene o no vida
        print(f"\n{digipymon_jugador.nombre} vs {digipymon_rival.nombre}")
        time.sleep(1)

        if digipymon_jugador.vida == 0:
                print(f"{digipymon_jugador.nombre} no puede luchar... Tiene 0 de vida")
                derrotas += 1
                time.sleep(1)

        elif digipymon_jugador.ataque > digipymon_rival.ataque:
                victorias += 1
                daño = digipymon_rival.ataque
                digipymon_jugador.vida -= daño
                if digipymon_jugador.vida < 0:
                    digipymon_jugador.vida = 0
                print(f"¡Victoria! {digipymon_jugador.nombre} vence pero pierde {daño} de vida")
                time.sleep(2)

        elif digipymon_rival.ataque >= digipymon_jugador.ataque:
                derrotas += 1
                daño = digipymon_rival.ataque - digipymon_jugador.ataque
                digipymon_jugador.vida -= daño
                if digipymon_jugador.vida < 0:
                    digipymon_jugador.vida = 0
                print(f"{digipymon_jugador.nombre} ha sido derrotado y pierde {daño} de vida")
                time.sleep(2)

    # Resultado final de la batalla
    if victorias > derrotas:
                ganancia = victorias  # 1 digicoin por victoria
                jugador.digicoins += ganancia
                print(f"\n¡Has ganado la batalla! Obtienes {ganancia} digicoins")
    elif derrotas > victorias:
                perdida = derrotas  # - 1 digicoin por derrota
                jugador.digicoins = max(jugador.digicoins - perdida, 0)
                print(f"\nHas perdido la batalla. Pierdes {perdida} digicoins")
    else:
         print("\nLa batalla terminó en empate. No ganas ni pierdes digicoins")
                
#Funcion tienda para comprar cualquiero objeto si tienes dinero
def digishop(jugador : Jugador, inventario : Inventario):
    print("")
    print("Bienvenido a la digishop")
    jugador.consultar_digicoins()
    time.sleep(1) 
    print("¿Qué desea?")
    time.sleep(1)
    print("---objetos comunes---")
    print("1. Digipyballs: 5 digicoins -> Con este objeto podrás capturar a los digipymons que te vayas encontrando en tu aventura")
    print("2. Pocion de vida: 5 digicoins -> Con este objeto podrás curarte 5 puntos de vida")
    print("3. Anabolizante: 10 digicoins -> Con este objeto tu daño de ataque aumentará en 5 puntos")
    print("---Objetos míticos---")
    print("4. Super digipyball: 10 digicoins -> Con este objeto podrás capturar a CUALQUIER digipymon, da igual el nivel")
    print("5. Semilla del ermitaño: 15 digicoins -> Con este objeto podrás curarte 20 puntos de vida")
    print("6. Puño de furia: 30 digicoins -> Con este objeto tu daño de ataque aumentará en 20 puntos")
    print("7. para salir de la tienda")

    #Bucle en la tienda para comprar objetos, que te resta el dinero y te comprueba el dinero que tienes una vez añadido el objeto a tu inventario
    salir_tienda = False
    while(salir_tienda == False):
        opcion_compra = int(input("Elige una opcion"))
        if opcion_compra == 1 and jugador.digicoins >= 5:
            print("Has comprado un digipyball")
            jugador.digicoins -= 5
            inventario.añadir_objeto("Digipyball", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 2 and jugador.digicoins >= 5:
            print("Has comprado una pocion de vida")
            jugador.digicoins -= 5
            inventario.añadir_objeto("Pocion de vida", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 3 and jugador.digicoins >= 10:
            print("Has comprado un anabolizante")
            jugador.digicoins -= 10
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
        elif opcion_compra == 6 and jugador.digicoins >= 30:
            print("Has comprado un puño de furia")
            jugador.digicoins -= 30
            inventario.añadir_objeto("Puño de furia", 1)
            jugador.consultar_digicoins()
        elif opcion_compra == 7:
            print("Hasta pronto")
            salir_tienda = True
        else:
            print("No tienes un duro o no has introducido una opcion correcta")

#Funcion de usar objeto
def usar_objeto(jugador: Jugador, inventario: Inventario):
    if inventario.objetos == {}: #Si el inventario no tiene nada (está vacío) lo mostramos por pantalla
        print("No puedes usar un objeto porque tu inventario está vacío")
    else:
        #Consultamos nuestro inventario llamando a la función antes creada y le preguntamos al jugador que objeto queremos usar
        consultar_inventario(inventario)
        usar_item = input("Que objeto quieres usar? ").strip()
        if usar_item not in inventario.objetos:
            print("Este objeto no está en tu inventario") #Si pones un objeto que no tienes, te muestra el mensaje
        else:
            #Aqui decimos que no se pueden usar objetos de captura (las digipyballs y las Super digipyballs)
            if usar_item in ["Digipyball", "Super digipyball"]:
                print("No puedes usar una digipyball")
            else:
                #Consultamos los digipymons que tengamos llamando a la función antes creada y le preguntamos al jugador a que digipymon le vamos a usar el objeto
                consultar_digipymon(jugador)
                usar_digipymon = str(input("Elige un digipymon para asignarle un objeto ")).strip()
                #Solo se pueden usar objetos de mejora de curación o daño a los digipymons que haya en el equipo
                for digipymon in jugador.lista_digipymon:
                    if digipymon.nombre == usar_digipymon:
                        if usar_item == "Pocion de vida":
                            digipymon.vida += 5
                            print(f"Has usado una {usar_item} en {usar_digipymon}")
                            print(f"Vida actual: {digipymon.vida}")
                        elif usar_item == "Anabolizante":
                            digipymon.ataque += 5
                            print(f"Has usado un {usar_item} en {usar_digipymon}")
                            print(f"Daño de ataque: {digipymon.ataque}")
                        elif usar_item == "Semilla del ermitaño":
                            digipymon.vida += 20
                            print(f"Has usado la {usar_item} en {usar_digipymon}")
                            print(f"Vida actual: {digipymon.vida}")
                        else: #puño de furia
                            digipymon.ataque += 20
                            print(f"Has usado un {usar_item} en {usar_digipymon}")
                            print(f"Daño de ataque: {digipymon.ataque}")
                    else:
                         print("Este digipymon no existe")

#Funcion para consultar tus digipymons
def consultar_digipymon(jugador: Jugador):
        if jugador.lista_digipymon:  
            print("\nTus Digipymons:")
            for digipymon in jugador.lista_digipymon:
                print(digipymon)
        else:
            print("\nAún no tienes Digipymons.")

#Funcion para consultar inventario (funciona)
def consultar_inventario(inventario: Inventario):
        if inventario.objetos:
            print("\nTu inventario:")
            for nombre, cantidad in inventario.objetos.items():
                print(f"{nombre}: {cantidad}")
        else:
            print("\nTu inventario está vacío.")

#Funcion main donde ejecuta el codigo
def main():
    print("Bienvenido al juego de digipymon")
    print("Introduce tu nombre de jugador")
    nombre = str(input())
    jugador = Jugador(nombre)
    nombre_enemigo = ListaNombres().obtener_nombre_entrenador()
    enemigo = Enemigo(nombre_enemigo)
    inventario = Inventario()
    print("\nHas despertado en la pacífica Región Luminara, un mundo lleno de aventuras y misterios por descubrir")
    time.sleep(1)
    print(f"Tu nombre es {nombre}, un joven entrenador decidido a convertirse en leyenda")
    time.sleep(1)
    print("En esta tierra, los Digipymons y los entrenadores se unen para enfrentar grandes desafíos")
    time.sleep(1)
    print("Prepárate para tu viaje, que apenas comienza...")
    time.sleep(1)
    print("Bienvenido a esta maravillosa región " + str(nombre))
    time.sleep (2)
    print("Este va a ser tu compañero en esta aventura")
    generar = generar_digipymon_aleatorio()
    print(generar)
    jugador.añadir_digipymon(generar)
    
    #Empieza el bucle del juego
    salir_bucle = False
    while(salir_bucle == False):
        menu()
        opcion = int(input("Elige una opción: "))
        if opcion == 1:
            #Funcion buscar un digipymon
            buscar_digipymon(jugador, inventario)
        elif opcion == 2:
            #Funcion combate
            combate(jugador, enemigo)
        elif opcion == 3:
            #Funcion digishop
            digishop(jugador, inventario)
        elif opcion == 4:
            #Funcion usar un objeto
            usar_objeto(jugador, inventario)
        elif opcion == 5:
            #Funcion para consultar inventario
            consultar_inventario(inventario)
        elif opcion == 6:
            #FUncion para consultar digipymon
            consultar_digipymon(jugador)
        elif opcion == 7:
            print("Gracias por jugar")
            salir_bucle = True
        else:
            print("Error, inserta una opción correcta")
main()