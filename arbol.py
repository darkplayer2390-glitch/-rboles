from nodo import Nodo

class Arbol:
    def crear_arbol(self, apnodo):
        print("Existe nodo izquierdo de " + apnodo.info + "? (s/n)")
        res = input()[0]
        if res == "s":
            print("Ingrese el valor del nodo del arbol")
            otro = Nodo(input()[0])
            apnodo.izq = otro
            self.crear_arbol(apnodo.izq)
        else:
            apnodo.izq = None

        print("Existe nodo derecho de " + apnodo.info + "? (s/n)")
        res = input()[0]
        if res == "s":
            print("Ingrese el valor del nodo del arbol")
            otro = Nodo(input()[0])
            apnodo.der = otro
            self.crear_arbol(apnodo.der)
        else:
            apnodo.der = None

    def preorden(self, apnodo):
        if apnodo is not None:
            print(apnodo.info)
            self.preorden(apnodo.izq)
            self.preorden(apnodo.der)

    def inorden(self, apnodo):
        if apnodo is not None:
            self.inorden(apnodo.izq)
            print(apnodo.info)
            self.inorden(apnodo.der)

    def postorden(self, apnodo):
        if apnodo is not None:
            self.postorden(apnodo.izq)
            self.postorden(apnodo.der)
            print(apnodo.info)

    def buscar(self, apnodo, valor):
        if apnodo is not None:
            if apnodo.info == valor:
                return True
            else:
                return self.buscar(apnodo.izq, valor) or self.buscar(apnodo.der, valor)
        else:
            return False

    def contar(self, apnodo):
        if apnodo is not None:
            return 1 + self.contar(apnodo.izq) + self.contar(apnodo.der)
        else:
            return 0

    def sumar(self, apnodo):
        if apnodo is not None:
            return int(apnodo.info) + self.sumar(apnodo.izq) + self.sumar(apnodo.der)
        else:
            return 0