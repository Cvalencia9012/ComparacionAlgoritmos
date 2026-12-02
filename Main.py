from GenerarArreglosPrueba import GenerarArreglosPrueba
from Ordenamientos import Ordenamientos
import time
import csv

def main():

    cantidades = [500000, 1000000, 10000000, 50000000]

    algoritmos = [
        ("Bubble Sort", Ordenamientos.burbuja),
        ("Quick Sort", Ordenamientos.quickSort),
        ("Shell Sort", Ordenamientos.shellSort),
        ("Radix Sort", Ordenamientos.radixSort),
        ("Intercalacion", Ordenamientos.intercalacion),
        ("Mezcla directa", Ordenamientos.mezclaDirecta),
        ("Mezcla natural", Ordenamientos.mezclaNatural)
    ]

    with open("resultados.csv", "a", newline="") as archivo:

        escritor = csv.writer(archivo)

        #escritor.writerow(["Cantidad", "Algoritmo", "Tiempo_ms"])

        for n in cantidades:

            datos = GenerarArreglosPrueba.uniforme(1, 100, n)

            print("\nCantidad de datos:", n)

            for nombre, metodo in algoritmos:

                if nombre == "Bubble Sort" and n >= 500000:
                    continue

                copia = datos.copy()

                print("Ejecutando:", nombre, flush=True)

                if nombre == "Intercalacion":

                    medio = len(copia) // 2
                    izquierda = sorted(copia[:medio])
                    derecha = sorted(copia[medio:])

                    inicio = time.perf_counter()
                    resultado = metodo(izquierda, derecha)
                    fin = time.perf_counter()

                    del izquierda, derecha

                else:

                    inicio = time.perf_counter()
                    resultado = metodo(copia)
                    fin = time.perf_counter()

                tiempo = (fin - inicio) * 1000

                print("Tiempo:", round(tiempo, 4), "ms")

                escritor.writerow([n, nombre, tiempo])

                archivo.flush()

                del copia, resultado

            del datos

if __name__ == "__main__":
    main()