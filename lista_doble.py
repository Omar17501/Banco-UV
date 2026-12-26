
# ==========================================
# NODO DE LA LISTA DOBLEMENTE ENLAZADA
# ==========================================

class Nodo:
    def __init__(self, cliente):
        self.cliente = cliente
        self.anterior = None
        self.siguiente = None


# ==========================================
# LISTA DOBLEMENTE ENLAZADA
# ==========================================

class ListaDoble:

    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    # AGREGAR CLIENTE
    def agregar(self, cliente):

        nuevo = Nodo(cliente)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo

        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo

        self.tamano += 1

    # MOSTRAR CLIENTES HACIA ADELANTE
    def mostrar(self):

        actual = self.cabeza

        while actual is not None:
            print(actual.cliente)
            actual = actual.siguiente

    # MOSTRAR CLIENTES HACIA ATRAS
    def mostrar_inverso(self):

        actual = self.cola

        while actual is not None:
            print(actual.cliente)
            actual = actual.anterior

    # ELIMINAR CLIENTE POR NOMBRE
    def eliminar(self, nombre):

        actual = self.cabeza

        while actual is not None:

            if actual.cliente[2] == nombre:

                if actual.anterior is not None:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente is not None:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior

                self.tamano -= 1
                return True

            actual = actual.siguiente

        return False

    # BUSCAR CLIENTE POR ID
    def buscar_por_id(self, cliente_id):

        actual = self.cabeza

        while actual is not None:

            if actual.cliente[0] == cliente_id:
                return actual.cliente

            actual = actual.siguiente

        return None

    # ELIMINAR CLIENTE POR ID
    def eliminar_por_id(self, cliente_id):

        actual = self.cabeza

        while actual is not None:

            if actual.cliente[0] == cliente_id:

                if actual.anterior is not None:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente is not None:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior

                self.tamano -= 1
                return True

            actual = actual.siguiente

        return False

    # ==========================================
    # BUSQUEDA LINEAL POR DOCUMENTO
    # ==========================================

    def buscar_lineal(self, documento):

        actual = self.cabeza
        pasos = 0

        documento = str(documento).strip()

        while actual is not None:

            pasos += 1

            documento_actual = str(actual.cliente[1]).strip()

            if documento_actual == documento:

                print("\nCliente encontrado.")
                print("Pasos realizados:", pasos)

                return actual.cliente

            actual = actual.siguiente

        print("\nCliente no encontrado.")
        print("Pasos realizados:", pasos)

        return None

    # ==========================================
    # BUSQUEDA BINARIA POR DOCUMENTO
    # ==========================================

    def buscar_binaria(self, documento):

        clientes = []
        actual = self.cabeza

        # COPIAR LOS CLIENTES A UN ARREGLO
        while actual is not None:
            clientes.append(actual.cliente)
            actual = actual.siguiente

        # ORDENAR EL ARREGLO POR DOCUMENTO
        # UTILIZANDO MERGE SORT
        def ordenar(lista):

            if len(lista) <= 1:
                return lista

            medio = len(lista) // 2

            izquierda = ordenar(lista[:medio])
            derecha = ordenar(lista[medio:])

            resultado = []
            i = 0
            j = 0

            while i < len(izquierda) and j < len(derecha):

                doc_izq = str(izquierda[i][1]).strip()
                doc_der = str(derecha[j][1]).strip()

                if doc_izq <= doc_der:
                    resultado.append(izquierda[i])
                    i += 1
                else:
                    resultado.append(derecha[j])
                    j += 1

            resultado.extend(izquierda[i:])
            resultado.extend(derecha[j:])

            return resultado

        clientes = ordenar(clientes)

        # REALIZAR BUSQUEDA BINARIA
        inicio = 0
        fin = len(clientes) - 1
        pasos = 0

        documento = str(documento).strip()

        while inicio <= fin:

            medio = (inicio + fin) // 2
            pasos += 1

            documento_medio = str(clientes[medio][1]).strip()

            if documento_medio == documento:

                print("\nCliente encontrado.")
                print("Pasos realizados:", pasos)

                return clientes[medio]

            elif documento < documento_medio:

                fin = medio - 1

            else:

                inicio = medio + 1

        print("\nCliente no encontrado.")
        print("Pasos realizados:", pasos)

        return None

    # ==========================================
    # ORDENAMIENTO MERGE SORT
    # POR APELLIDOS Y NOMBRE
    # ==========================================

    def merge_sort(self):

        clientes = []
        actual = self.cabeza

        while actual is not None:
            clientes.append(actual.cliente)
            actual = actual.siguiente

        # DIVIDIR Y ORDENAR
        def ordenar(lista):

            if len(lista) <= 1:
                return lista

            medio = len(lista) // 2

            izquierda = ordenar(lista[:medio])
            derecha = ordenar(lista[medio:])

            return mezclar(izquierda, derecha)

        # MEZCLAR LAS DOS MITADES
        def mezclar(izquierda, derecha):

            resultado = []
            i = 0
            j = 0

            while i < len(izquierda) and j < len(derecha):

                clave_izquierda = (
                    str(izquierda[i][3]).lower(),
                    str(izquierda[i][2]).lower()
                )

                clave_derecha = (
                    str(derecha[j][3]).lower(),
                    str(derecha[j][2]).lower()
                )

                if clave_izquierda <= clave_derecha:
                    resultado.append(izquierda[i])
                    i += 1

                else:
                    resultado.append(derecha[j])
                    j += 1

            resultado.extend(izquierda[i:])
            resultado.extend(derecha[j:])

            return resultado

        # ORDENAR CLIENTES
        clientes_ordenados = ordenar(clientes)

        # RECONSTRUIR LA LISTA DOBLE
        self.cabeza = None
        self.cola = None
        self.tamano = 0

        for cliente in clientes_ordenados:
            self.agregar(cliente)
