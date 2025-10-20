def ordenamiento_mezcla(array):
    if len(array) > 1:
        mitad = len(array) // 2
        izquierda = array[:mitad]
        derecha = array[mitad:]
        ordenamiento_mezcla(izquierda)
        ordenamiento_mezcla(derecha)

        i = j = k = 0
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                array[k] = izquierda[i]
                i += 1
            else:
                array[k] = derecha[j]
                j += 1
            k += 1
        while i < len(izquierda):
            array[k] = izquierda[i]
            i += 1
            k += 1
        while j < len(derecha):
            array[k] = derecha[j]
            j += 1
            k += 1

    return array

if __name__ == "__main__":
    Lista = [38, 27, 43, 3, 9, 82, 10, 1, 4]
    print(ordenamiento_mezcla(Lista))