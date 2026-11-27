# 4. El problema de bin packing es un problema de optimización que busca ubicar un
# conjunto de elementos E dentro de la menor cantidad posible de contenedores. Cada
# elemento “i” tiene un peso wi
# . Los contenedores son ilimitados, idénticos y pueden
# soportar P peso. Proponer resolver este problema utilizando algoritmos genéticos.

# individuo: vector de enteros. pueden tomar desde 0 hasta E-1. cada pos representa un elemento
# generación: al inicio de la generacion se chequea que todos los individuos respeten que en cada 
# contenedor solo haya <=p peso.
# Los individuos de una generacion, excepto la primera, son producto del cruce de dos elite anteriores
# los elite son los individuos en el 50% con mejor solucion. Cada posicion del gen del hijo tiene
# 1/2 chance de ser de su padre1 y 1/2 de padre2. Luego de ser seleccionado, cada pos tiene 1/e chance
# de ser mutado por un numero aleatorio del rango [0,e-1]. Cada pareja tendra 4 hijos.
# repito hasta la cantidad de iteraciones que se quiere o a la precisión de la solucion que se quiera

import math
import random


def binPackingGenetico(elementos:list[int], pesos:list[int], pesoMaximo:int,
                        tamañoGeneracion:int=10,mutacion:int=10,maxIt:int=10):
    def generarIndividuos(elementos:list[int], tamañoGeneracion:int)->list[list[int]]:
        individuosGenerados=[]
        for i in range(tamañoGeneracion):
            individuo=[]
            for j in range(len(elementos)):
                individuo.append(random.randint(0,len(elementos)-1))
            individuosGenerados.append(individuo)
        return individuosGenerados
    def limpiarDefectuosos(individuos, elementos, pesos)->list[list[int]]:
        def respetaPesos(individuo,pesos):
            contenedores = [0] * len(individuo)
            for i in range(len(individuo)):
                contenedores[individuo[i]] += pesos[i]
                if contenedores[individuo[i]] > pesoMaximo:
                    return False
            return True
        return [x for x in individuos if respetaPesos(x,pesos)]
    def cantidadContenedores(individuo):
        contenedores = {}
        for i in individuo:
            if contenedores.get(i) == None:
                contenedores[i] = i
        return len(contenedores.keys())
    def masAptos(individuos:list[list[int]])->list[list[int]]:
        ordenados:list = sorted(individuos, key= lambda i: cantidadContenedores(i))
        return ordenados[0:(len(ordenados)+1)//2]
    def masApto(individuos)->list[int]:
        return min(limpiarDefectuosos(individuos,elementos,pesos), key=lambda i:cantidadContenedores(i))
    def procrear(padre1, padre2):
        def cualElijo()->int:
            return random.randint(0,1)
        def muto()->bool:
            if random.randint(0,mutacion) == 0:
                return True
            return False
        def cualMuto()->int:
            return random.randint(0,len(padre1)-1)
        def nuevoGen():
            return random.randint(0,len(padre1)-1)
        padres = [padre1,padre2]
        individuo = padre1.copy()
        for i in range(len(individuo)):
            individuo[i] = padres[cualElijo()][i]
        if muto():
            individuo[cualMuto()] = nuevoGen()
        return individuo
    def generarNuevaGeneracion(elite, tamañoGeneracion)->list[list[int]]:
        nuevaGeneracion=[]
        medioElite = len(elite)//2
        while len(nuevaGeneracion)<tamañoGeneracion:
            i = len(nuevaGeneracion) % len(elite)
            nuevaGeneracion.append(procrear(elite[i], elite[(medioElite+i)%len(elite)]))
        return nuevaGeneracion
    nuevaGeneracion:list[list[int]] = generarIndividuos(elementos, tamañoGeneracion)
    it=0
    # mejorGen:list[int] = [x for x in range(len(elementos))]
    mejorGen:list[int] = [0 for x in range(len(elementos))]
    while it < maxIt:
        individuos = limpiarDefectuosos(nuevaGeneracion, elementos, pesos)
        print(masApto(individuos), cantidadContenedores(masApto(individuos)))
        mejorGen = masApto([mejorGen, masApto(individuos)])
        elite = masAptos(individuos)
        nuevaGeneracion = generarNuevaGeneracion(elite, tamañoGeneracion)
        it+=1
    return mejorGen

elementos = [0,1,2,3]
pesos = [1,2,4,2]
print(binPackingGenetico(elementos,pesos,4))