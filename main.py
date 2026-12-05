from nodo import Nodo
from arbol import Arbol

def main():
    arbol = Arbol()
    raiz = None
    arbolCreado = False
    opcion = -1

    while True:
        print("IMPLEMENTACION DE ARBOLES")
        print("1. Crear arbol")
        print("2. Recorrer arbol en preorden")
        print("3. Recorrer arbol en inorden")
        print("4. Recorrer arbol en postorden")
        print("5. Buscar elemento")
        print("6. Contar elementos")
        print("7. Sumar elementos")
        print("8. Salir")
        print("Ingrese una opcion: ", end="")

        try:
            opcion = int(input())
            print()

            match opcion:
                case 1:
                    print("Ingrese el valor del nodo raiz del arbol")
                    raiz = Nodo(input()[0])
                    arbol.crear_arbol(raiz)
                    arbolCreado = True
                    print("Arbol creado exitosamente")
                case 2:
                    if arbolCreado:
                        print("Recorrido en preorden:")
                        arbol.preorden(raiz)
                    else:
                        print("No se ha creado el arbol")
                case 3:
                    if arbolCreado:
                        print("Recorrido en inorden:")
                        arbol.inorden(raiz)
                    else:
                        print("No se ha creado el arbol")
                case 4:
                    if arbolCreado:
                        print("Recorrido en postorden:")
                        arbol.postorden(raiz)
                    else:
                        print("No se ha creado el arbol")
                case 5:
                    if arbolCreado:
                        print("Ingrese el valor a buscar:")
                        valor = input()[0]
                        if arbol.buscar(raiz, valor):
                            print(f"El elemento {valor} se encuentra en el arbol")
                        else:
                            print(f"El elemento {valor} no se encuentra en el arbol")
                    else:
                        print("No se ha creado el arbol")
                case 6:
                    if arbolCreado:
                        print(f"El numero de elementos en el arbol es: {arbol.contar(raiz)}")
                    else:
                        print("No se ha creado el arbol")
                case 7:
                    if arbolCreado:
                        print(f"La suma de los elementos en el arbol es: {arbol.sumar(raiz)}")
                    else:
                        print("No se ha creado el arbol")
                case 8:
                    print("Saliendo del programa...")
                    break
                case _:
                    print("Opcion invalida. Por favor, ingrese una opcion valida.")
        except ValueError:
            opcion = -1
            print("Error: Por favor, ingrese un numero valido.")
if __name__ == "__main__":
    main()