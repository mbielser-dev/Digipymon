def consultar_digipymon(jugador):

    def consultar_digipymon(jugador):
        if jugador.lista_digipymon:  
            print("\nTus Digipymons:")
            for digipymon in jugador.lista_digipymon:
                print(digipymon)
        else:
            print("\nAún no tienes Digipymons.")


def consultar_inventario(inventario):
    def consultar_inventario(inventario):
        if inventario.objetos:  
            print("\nTu inventario:")
            for nombre, cantidad in inventario.objetos.items():
                print(f"{nombre}: {cantidad}")
        else:
            print("\nTu inventario está vacío.")
