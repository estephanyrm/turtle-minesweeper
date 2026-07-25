#Integrantes:
#Faider Asprilla Torres
#Juan José Herrera Largo
#Estephany Ruales Mazo
#Juan David Martínez González

#Built for python 3.12.4

from turtle import*
import random
import time

#Especificación de la matriz/entorno.
Mapping_Sketch = [
    [0,1,1,0,0,1],
    [0,0,1,1,0,1],
    [0,0,0,0,0,1],
    [0,1,0,1,0,0]
]

#Especificación del tamaño de las cuadrículas (Factor de Escala).
L = 160

#Especificación de la velocidad de simulación.
S = 6

#Definición de la función principal
def Turtle_Minesweeper(Mapping_Sketch,L,S):

    # Preparación de variables y funciones de la tortuga que usaremos en las siguientes funciones.
    xd,yd,fe = -500,320,L
    t = Turtle()
    t.speed(S)

    #Función de dibujar una (1) casilla.
    def Square_Drawing(x,y,PenColor,FillColor):
        t.pencolor(PenColor)
        t.fillcolor(FillColor)
        t.goto(x,y)
        t.begin_fill()
        t.pendown()
        t.goto(x+fe,y)
        t.goto(x+fe,y-fe)
        t.goto(x,y-fe)
        t.goto(x,y)
        t.end_fill()
        t.penup()
    
    #Preparación de arreglos que usaremos en las siguientes funciones.
    CoordSin = []
    CoordFx = []
    CoordFy = []

    #Ciclo de función de dibujar la casilla hasta completar la cuadrícula entera, rellenando con blanco las casillas con mina, y, con azul las que no.
    #Además se guarda la ubicación cartesiana de las casillas con mina o sin mina en arreglos respectivos para cada una en su vector X e Y. 
    def Grid_Drawing(xd,yd,fe,CoordSin):
        t.penup()
        t.goto(xd,yd)
        t.pendown()
        y = yd
        for i in range(len(Mapping_Sketch)):
            x = xd
            for j in range(len(Mapping_Sketch[i])):
                if Mapping_Sketch[i][j] == 1:
                    FillColor = "blue"
                    CoordFx.append(x+fe/2)
                    CoordFy.append(y-fe/2)
                elif Mapping_Sketch[i][j] == 0:
                    FillColor = "white"
                    CoordSin.append([x,y])
                Square_Drawing(x,y,"black",FillColor)
                x += fe
            y -= fe
        t.hideturtle()

    #Se ejecuta la función de dibujar la cuadrícula entera.
    Grid_Drawing(xd,yd,fe,CoordSin)

    #Se hace la configuración previa de la tortuga que usaremos para explorar la cuadrícula.
    t2 = Turtle()
    t2.hideturtle()
    t2.speed(S)
    t2.shape("turtle")
    t2.shapesize(fe*0.025)
    t2.fillcolor("green")

    #Se define la función más grande en la que está todo el movimiento de la tortuga y el comportamiento de su entorno.
    def Minesweeper(xd,yd,fe,CoordSin):
        #Se lleva a la tortuga a una casilla aleatoria sin mina.
        t2.penup()
        cposicion = []
        for i in range(len(CoordSin)):
            cposicion.append([CoordSin[i][0], CoordSin[i][1]])
        c = random.choice(cposicion)
        x = c[0]+fe/2
        y = c[1]-fe/2
        t2.goto(x,y)
        t2.showturtle()
        t2.penup()

        #Se crean listas en las que almacenaremos la posición de una casilla dependiendo de su color.
        Red = set()
        Yellow = set()

        #Se crea una condicional indefinida que controla las condicionales del color del que se pintará el cuadro, y, el movimiento aleatorio de la tortuga.
        while True:
            print("Explorando...")
            t.speed(0)
            poss = (round(t2.xcor()), round(t2.ycor()))
            for i in range(len(CoordFx)):
                if (round(CoordFx[i]), round(CoordFy[i])) == poss:
                    if (CoordFx[i], CoordFy[i]) not in Red:
                        Square_Drawing((round(CoordFx[i]-fe/2)),(round(CoordFy[i]+fe/2)),"red","red")
                        Red.add((CoordFx[i], CoordFy[i]))
                    break

            if poss not in Yellow and poss != (round(CoordFx[i]), round(CoordFy[i])):
                Square_Drawing((round(t2.xcor()-fe/2)),(round(t2.ycor()+fe/2)),"yellow","yellow")
                Yellow.add(poss)

            #Se crea una condicional que verifica si el número de casillas pintadas es igual al número de casillas disponibles en la cuadrícula, si es así, rompe el ciclo indefinido.
            if len(Red)+len(Yellow) == len(Mapping_Sketch)*len(Mapping_Sketch[0]):
                t2.goto(poss)
                break
                
            #Se crea una matriz que almacena las direcciones disponibles.
            Directions = []

            #Se crean condicionales que verifican que añaden la dirección a la matriz, siempre y cuando el siguiente movimiento en esta dirección no se salga de la cuadrícula ni sea en una mina ya revisada.
            if (t2.xcor() - fe >= xd and 
                (round(t2.xcor() - fe), round(t2.ycor())) not in Red):
                Directions.append(180)

            if (t2.xcor() + fe <= xd + len(Mapping_Sketch[0]) * fe and 
                (round(t2.xcor() + fe), round(t2.ycor())) not in Red):
                Directions.append(0)

            if (t2.ycor() - fe >= yd - len(Mapping_Sketch) * fe and 
                (round(t2.xcor()), round(t2.ycor() - fe)) not in Red):
                Directions.append(270)

            if (t2.ycor() + fe <= yd and 
                (round(t2.xcor()), round(t2.ycor() + fe)) not in Red):
                Directions.append(90)

            #Se crea una condicional en caso de que no hayan direcciones disponibles, la cual imprime un mensaje y después cierra el programa.
            if not Directions:
                t2.goto(poss)
                print("¡La tortuga no puede moverse en ninguna dirección!\nCerrando programa...")
                time.sleep(3)
                exit()

            #Se escoge una dirección aleatoria disponible y se mueve hacía esta.
            Direction = random.choice(Directions)
            t2.setheading(Direction)
            t2.forward(fe)

        #Se crea una matriz para guardar la posición simplificada de las minas en la matriz.
        Mines_Found = []

        #Se verifica por filas la posición de las minas en la matriz, y se van añadiendo a la matriz de las minas (X,Y).
        for i in range(len(Mapping_Sketch)):
            for j in range(len(Mapping_Sketch[i])):
                if Mapping_Sketch[i][j] == 1:
                    MinesOL = []
                    MinesOL.append(i)
                    MinesOL.append(j)
                    Mines_Found.append(MinesOL)

        #Se imprime la cantidad de minas en la matriz.
        print(f"-------------------------------------------------\nMinas encontradas en las regiones:\n{Mines_Found}\n-------------------------------------------------")

    #Se corre la función antes definida para el movimiento y comportamiento de la tortuga y su entorno.
    Minesweeper(xd,yd,fe,CoordSin)
    done()

#Llamado de la función principal.
Turtle_Minesweeper(Mapping_Sketch,L,S)