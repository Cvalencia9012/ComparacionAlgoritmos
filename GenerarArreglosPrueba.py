import random

class GenerarArreglosPrueba:

    @staticmethod
    def uniforme(primero, ultimo, cantidad):
        datos = []

        for i in range(cantidad):
            datos.append(random.randint(primero, ultimo))

        return datos

    @staticmethod
    def printArray(lista):
        for i in range(len(lista)):
            print("a[", i, "]=", lista[i])