# Turtle Minesweeper — Exploración Autónoma de Cuadrícula

Simulación gráfica en Python de una "tortuga" que explora de forma **autónoma y aleatoria** una cuadrícula tipo Buscaminas, detectando y marcando las casillas con "mina" (en rojo) y las casillas seguras ya visitadas (en amarillo), hasta cubrir toda la cuadrícula. Al finalizar, imprime en consola la ubicación de todas las minas encontradas en la matriz.

## Demo

![Demo del programa](assets/demo.gif)

## Características

- Renderizado gráfico de la cuadrícula con el módulo `turtle`, coloreando cada casilla según su tipo (mina = azul antes de explorar, luego rojo al detectarla; segura = blanco, luego amarillo al visitarla).
- Algoritmo de exploración aleatoria: la tortuga inicia en una casilla segura al azar y se mueve en direcciones válidas (arriba, abajo, izquierda, derecha) evitando salirse de la cuadrícula o repetir casillas con mina ya detectadas.
- Condición de parada automática cuando se han visitado todas las casillas de la cuadrícula.
- Manejo del caso límite en que la tortuga queda sin movimientos disponibles (se detiene y cierra el programa con un mensaje).
- Al finalizar, imprime en consola un resumen con la posición (fila, columna) de todas las minas de la matriz.
- Cuadrícula, tamaño de casillas y velocidad de simulación totalmente configurables desde variables al inicio del script (`Mapping_Sketch`, `L`, `S`).

## Tecnologías

- Python 3.12+
- `turtle` / `tkinter` (gráficos vectoriales, incluidos en la librería estándar)

## Estructura del proyecto

```
turtle-minesweeper/
├── main.py            # Simulación completa (matriz, dibujo y exploración)
```

## Instalación

Este proyecto **no requiere paquetes externos** (solo usa la librería estándar de Python).

## Cómo ejecutarlo

1. Clona o descarga el repositorio.
2. Entra a la carpeta del proyecto:
   ```bash
   cd turtle-minesweeper
   ```
3. Ejecuta el programa:
   ```bash
   python main.py
   ```
4. Se abrirá una ventana gráfica mostrando la cuadrícula y cómo la tortuga la explora automáticamente. Al terminar, revisa la consola para ver el listado de minas encontradas.

### Personalizar la cuadrícula

Puedes editar directamente en `main.py` la matriz `Mapping_Sketch` (0 = casilla segura, 1 = mina), el tamaño de cada casilla (`L`) y la velocidad de la simulación (`S`, de 1 a 10, o 0 para velocidad máxima).

## Contexto académico

Proyecto final grupal desarrollado en la asignatura de Lógica y Algoritmos, como ejercicio de aplicación de matrices, recursión de estados, manejo de estructuras de datos (listas y conjuntos) y gráficos con `turtle`.


