class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


def construir_arbol(raiz):
    cola = [raiz]

    while cola:
        nodo = cola.pop(0)
        print("Nodo actual:", nodo.valor)
        respuesta = input("¿Deseas agregar un nodo a la izquierda? (s/n): ")
        if respuesta == "s":
            nodo.izquierda = Nodo(int(input("Ingresa el valor: ")))
            cola.append(nodo.izquierda)

        respuesta = input("¿Deseas agregar un nodo a la derecha? (s/n): ")

        if respuesta == "s":
            nodo.derecha = Nodo(int(input("Ingresa el valor: ")))
            cola.append(nodo.derecha)


def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):

    if nodo is not None:
        print(" " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel+1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel+1, "Derecha: ")


raiz = Nodo(1)

construir_arbol(raiz)

print("Arbol resultante:")
imprimir_arbol(raiz)