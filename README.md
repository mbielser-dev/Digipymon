Digipymon

Videojuego de rol, captura de criaturas y combate por turnos en consola desarrollado en **Python**, aplicando Programación Orientada a Objetos (POO) y arquitectura modular. Proyecto final de programación del primer curso de **Desarrollo de Aplicaciones Multiplataforma (DAM)**.

Características del juego:
- Exploración y captura (`Región Luminara`): Búsqueda de criaturas salvajes con atributos y tipos elementales aleatorios (*fuego*, *agua*, *planta*) y probabilidad de captura dinámica según su nivel. Equipo máximo de 6 *Digipymon*.
- Combate por turnos contra entrenadores: Enfrentamientos 1 contra 1 frente a rivales generados dinámicamente, con cálculo de daño en función del ataque y recompensas o penalizaciones en *digicoins*.
- Tienda (`Digishop`) e inventario: Economía interna basada en *digicoins* para adquirir objetos comunes y míticos:
  - Captura: `Digipyball` (probabilidad según nivel) y `Super digipyball` (100 % de captura).
  - Curación y mejora: `Poción de vida` (+5 vida), `Semilla del ermitaño` (+20 vida), `Anabolizante` (+5 ataque) y `Puño de furia` (+20 ataque).
- Diseño orientado a objetos: Código modularizado en clases independientes y respaldado por su diagrama UML (`Diagrama (1).pdf`).

Estructura del proyecto:
- `main.py`: Punto de entrada, menús interactivos y lógica principal de exploración, combate y tienda.
- `digipymon.py`: Modelo de la criatura con atributos (`nombre`, `vida`, `ataque`, `tipo`, `nivel`).
- `jugador.py`: Gestión del entrenador, su equipo de *Digipymon* y saldo de *digicoins*.
- `enemigo.py`: Generación y gestión del equipo de los entrenadores rivales.
- `inventario.py`: Control mediante diccionario de objetos adquiridos y consumo de ítems.
- `lista_nombres.py`: Generador aleatorio de nombres para criaturas y entrenadores.
- `Diagrama (1).pdf`: Diagrama UML de clases y relaciones del sistema.

Cómo ejecutarlo:
1. Clona el repositorio:
   ```bash
   git clone [https://github.com/mbielser-dev/Digipymon.git](https://github.com/mbielser-dev/Digipymon.git)
