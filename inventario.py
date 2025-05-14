class Inventario:
    """
    Clase que gestiona el inventario del jugador.

    Guarda los objetos que el jugador va consiguiendo y permite usarlos.
    """

    def __init__(self):
        """
        Constructor por defecto.

        Inicializa el inventario como un diccionario vacío.
        """
        self.objetos = {}

    def añadir_objeto(self, nombre, cantidad):
        """
        Añade objetos al inventario. Si ya existe, suma la cantidad.

        :param nombre: Nombre del objeto (str).
        :param cantidad: Cuántos se quieren añadir (int).
        """
        print("Añadiendo...")
        if nombre in self.objetos:
            self.objetos[nombre] += cantidad
            print(f"Se ha añadido un {nombre + 1} a tu inventario")
            print(f"Tienes {cantidad} en el inventario")
        else:
            self.objetos[nombre] = cantidad

    def usar_objeto(self, objeto):
        """
        Usa un objeto del inventario. Resta 1 a su cantidad y lo elimina si llega a 0.

        :param objeto: Nombre del objeto a usar (str).
        """
        if objeto in self.objetos:
            self.objetos[objeto] -= 1
            if self.objetos[objeto] == 0:
                del self.objetos[objeto]
                print(f"Has usado un {objeto} y ha sido eliminado del inventario")
            elif self.objetos[objeto] > 0:
                print("Has usado un objeto, te quedan " + str(self.objetos[objeto]))
        else:
            print("El inventario está vacío")
