class Ordenamientos:

    @staticmethod
    def burbuja(lista):
        n = len(lista)

        for i in range(n - 1):
            for j in range(n - 1 - i):
                if lista[j] > lista[j + 1]:
                    aux = lista[j]
                    lista[j] = lista[j + 1]
                    lista[j + 1] = aux

        return lista

    @staticmethod
    def quickSort(lista):
        if len(lista) <= 1:
            return lista

        pivote = lista[len(lista) // 2]

        izquierda = []
        iguales = []
        derecha = []

        for numero in lista:
            if numero < pivote:
                izquierda.append(numero)
            elif numero > pivote:
                derecha.append(numero)
            else:
                iguales.append(numero)

        return Ordenamientos.quickSort(izquierda) + iguales + Ordenamientos.quickSort(derecha)

    @staticmethod
    def shellSort(lista):
        n = len(lista)
        salto = n // 2

        while salto > 0:
            for i in range(salto, n):
                aux = lista[i]
                j = i

                while j >= salto and lista[j - salto] > aux:
                    lista[j] = lista[j - salto]
                    j = j - salto

                lista[j] = aux

            salto = salto // 2

        return lista

    @staticmethod
    def radixSort(lista):
        if len(lista) == 0:
            return lista

        mayor = max(lista)
        exp = 1

        while mayor // exp > 0:
            grupos = [[] for i in range(10)]

            for numero in lista:
                digito = (numero // exp) % 10
                grupos[digito].append(numero)

            lista = []

            for grupo in grupos:
                for numero in grupo:
                    lista.append(numero)

            exp = exp * 10

        return lista

    @staticmethod
    def intercalacion(izquierda, derecha):
        lista = []
        i = 0
        j = 0

        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] <= derecha[j]:
                lista.append(izquierda[i])
                i = i + 1
            else:
                lista.append(derecha[j])
                j = j + 1

        while i < len(izquierda):
            lista.append(izquierda[i])
            i = i + 1

        while j < len(derecha):
            lista.append(derecha[j])
            j = j + 1

        return lista

    @staticmethod
    def intercalacion(izquierda, derecha):
        lista = []
        i = 0
        j = 0

        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] <= derecha[j]:
                lista.append(izquierda[i])
                i = i + 1
            else:
                lista.append(derecha[j])
                j = j + 1

        while i < len(izquierda):
            lista.append(izquierda[i])
            i = i + 1

        while j < len(derecha):
            lista.append(derecha[j])
            j = j + 1

        return lista

    @staticmethod
    def mezclaDirecta(lista):
        if len(lista) <= 1:
            return lista

        medio = len(lista) // 2

        izquierda = Ordenamientos.mezclaDirecta(lista[:medio])
        derecha = Ordenamientos.mezclaDirecta(lista[medio:])

        return Ordenamientos.intercalacion(izquierda, derecha)

    @staticmethod
    def mezclaNatural(lista):
        if len(lista) <= 1:
            return lista

        while True:
            grupos = []
            grupo = [lista[0]]

            for i in range(1, len(lista)):
                if lista[i] >= lista[i - 1]:
                    grupo.append(lista[i])
                else:
                    grupos.append(grupo)
                    grupo = [lista[i]]

            grupos.append(grupo)

            if len(grupos) == 1:
                return lista

            nueva = []

            for i in range(0, len(grupos), 2):
                if i + 1 < len(grupos):
                    resultado = Ordenamientos.intercalacion(
                        grupos[i], grupos[i + 1]
                    )
                else:
                    resultado = grupos[i]

                for numero in resultado:
                    nueva.append(numero)

            lista = nueva