"""constructor por defecto """
class Inventario:
    def __init__(self):
        self.objetos = {}
    
    """Metodo que recibe el nombre y la cantidad"""
    def añadir_objeto(self, nombre, cantidad):
        if nombre in self.objetos:
            print("Añadiendo...")
            self.objetos[nombre] += cantidad
        else:
            print("Añadiendo...")
            self.objetos[nombre] = cantidad

    
    def usar_objeto(self, objeto):
        if objeto in self.objetos:
            self.objetos[objeto] -= 1
            if self.objetos [objeto] == 0:
                del self.objetos[objeto]
                print("Has usado un objeto y ha sido eliminado del inventario")
            elif self.objetos[objeto] > 0:
                print("Has usado un objeto, te quedan " + str(self.objetos[objeto]))
        else:
            print("No tienes el objeto '{objeto}' en tu inventario")
