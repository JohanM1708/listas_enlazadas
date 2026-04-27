class Nodo:
    def __init__(self, data):
        self.data = data
        self.next = None


class ListaEnlazadaSimple:
    def __init__(self):
        self.head = None

    # Ejercicio 1
    def prepend(self, data):
        nuevo = Nodo(data)
        nuevo.next = self.head
        self.head = nuevo

    def append(self, data):
        nuevo = Nodo(data)
        if not self.head:
            self.head = nuevo
            return

        actual = self.head
        while actual.next:
            actual = actual.next
        actual.next = nuevo

    def __str__(self):
        actual = self.head
        resultado = ""
        while actual:
            resultado += str(actual.data) + "->"
            actual = actual.next
        return resultado + "None"

    # Ejercicio 2
    def delete_value(self, value):
        actual = self.head

        if actual and actual.data == value:
            self.head = actual.next
            return

        prev = None
        while actual and actual.data != value:
            prev = actual
            actual = actual.next

        if actual:
            prev.next = actual.next

    # Ejercicio 3
    def insert(self, index, value):
        nuevo = Nodo(value)

        if index == 0:
            nuevo.next = self.head
            self.head = nuevo
            return

        actual = self.head
        for _ in range(index - 1):
            if not actual:
                return
            actual = actual.next

        nuevo.next = actual.next
        actual.next = nuevo

    # Ejercicio 4
    def search(self, value):
        actual = self.head
        index = 0
        while actual:
            if actual.data == value:
                return True, index
            actual = actual.next
            index += 1
        return False, -1

    def count(self, value):
        actual = self.head
        contador = 0
        while actual:
            if actual.data == value:
                contador += 1
            actual = actual.next
        return contador

    # Ejercicio 5
    def reverse(self):
        prev = None
        actual = self.head

        while actual:
            siguiente = actual.next
            actual.next = prev
            prev = actual
            actual = siguiente

        self.head = prev


# Pruebas rápidas
if __name__ == "__main__":
    lista = ListaEnlazadaSimple()

    lista.append(1)
    lista.append(2)
    lista.append(3)
    lista.prepend(0)

    print(lista)

    lista.delete_value(2)
    print(lista)

    lista.insert(1, 9)
    print(lista)

    print(lista.search(3))
    print(lista.count(1))

    lista.reverse()
    print(lista)
