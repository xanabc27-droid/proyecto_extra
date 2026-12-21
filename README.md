\# Target Match



Juego de consola en Python basado en la eliminación de parejas válidas sobre un tablero.



\## Estructura del proyecto

\- `src/main.py`: punto de entrada y bucle principal de partida.

\- `src/juego.py`: gestión de reglas, fases, errores y procesamiento de jugadas.

\- `src/tablero.py`: representación de la rejilla, validación de conexión adyacente y eliminación de parejas.

\- `src/modelos.py`: modelos de datos (`Celda` y validación de parejas).



\## Cómo ejecutarlo

python src/main.py



Para salir de la partida, escribe `salir`.



\## Reglas comprobadas

\- Parejas iguales o que suman 10 (según fase activa).

\- Conexión adyacente ortogonal entre celdas distintas.

\- Control de errores y validación de formato de coordenadas.

