class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
//Este es un cambio por Julián Fumarola

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None
        self.cola = None

    def insert_node(self, data):
        new_node = Node(data)
        if self.cabeza is None:
            self.cabeza = new_node
            self.cola = new_node
        else:
            self.insert_node_recursive(self.cola, new_node)

        posicion = self.get_node_posicion(new_node)
        print(f"Nodo insertado en la posicion {posicion}.")

    def insert_node_recursive(self, current, new_node):
        if current.next is not None:
            self.insert_node_recursive(current.next, new_node)
        else:
            new_node.prev = current
            current.next = new_node
            self.cola = new_node

    def search_node(self, data):
        return self.search_node_recursive(self.cabeza, data, posicion=0)

    def search_node_recursive(self, current, data, posicion):
        if current is None:
            return None
        posicion += 1
        if current.data == data:
            return posicion
        return self.search_node_recursive(current.next, data, posicion)

    def get_node_posicion(self, node):
        return self.get_node_posicion_recursive(self.cabeza, node, posicion=0)

    def get_node_posicion_recursive(self, current, node, posicion):
        if current is None:
            return posicion
        posicion += 1
        if current is node:
            return posicion
        return self.get_node_posicion_recursive(current.next, node, posicion)

    def sort_list(self, reverse=False):
        # Convertir la lista enlazada a una lista simple
        elements = []
        current = self.cabeza
        while current is not None:
            elements.append(current.data)
            current = current.next

        # Ordenar la lista simple
        elements.sort(reverse=reverse)

        # Actualizar la lista enlazada con los elementos ordenados
        self.cabeza = None
        self.cola = None
        for data in elements:
            self.insert_node(data)

    def print_list(self):
        current = self.cabeza
        posicion = 0
        while current is not None:
            posicion += 1
            next_posicion = self.get_node_posicion(current.next) if current.next else None
            prev_posicion = self.get_node_posicion(current.prev) if current.prev else None
            print(f"Dato: {current.data}, Siguiente: {next_posicion}, Anterior: {prev_posicion}")
            current = current.next

def create_linked_list():
    linked_list = ListaEnlazada()
    while True:
        print("\n--- Menu ---")
        print("1. Insertar Nodo")
        print("2. Buscar Nodo")
        print("3. Imprimir Lista")
        print("4. Ordenar Lista (Ascendente)")
        print("5. Ordenar Lista (Descendente)")
        print("6. Salir")

        choice = int(input("Intoduzca una opcion: "))

        if choice == 1:
            data = input("Introduzca el valor del nodo: ")
            linked_list.insert_node(data)
        elif choice == 2:
            data = input("Introduzca el valor a buscar: ")
            posicion = linked_list.search_node(data)
            if posicion:
                print(f"Nodo encontrado en la posicion {posicion}.")
            else:
                print("Nodo no encontrado.")
        elif choice == 3:
            linked_list.print_list()
        elif choice == 4:
            linked_list.sort_list(reverse=False)
            print("Lista ordenada de forma ascendente.")
        elif choice == 5:
            linked_list.sort_list(reverse=True)
            print("Lista ordenada de forma descendente.")
        elif choice == 6:
            break
        else:
            print("Porfavor seleccione una opcion valida")


def main():
    print("--- Lista enlazada ---")
    create_linked_list()


if __name__ == '__main__':
    main()
