#Requisito numero 3
'''Avance inicial de al menos una estructura de datos (lista enlazada, pila o cola)
que se utilizará en el sistema, aunque aún no esté integrada al 100% con el resto
del programa.
'''

# Clase que representa un nodo de la cola
class Nodo:

    # Constructor del nodo
    def __init__(self, estudiante):

        # Guarda la información del estudiante
        self.estudiante = estudiante

        # Apunta al siguiente nodo de la cola
        self.siguiente = None


# Clase que implementa una cola de espera
class ColaEspera:

    # Constructor de la cola
    def __init__(self):

        # Primer elemento de la cola
        self.frente = None

        # Último elemento de la cola
        self.final = None

    # Agrega un estudiante al final de la cola
    def encolar(self, estudiante):

        # Se crea un nuevo nodo con la información recibida
        nuevo = Nodo(estudiante)

        # Si la cola está vacía, el nuevo nodo será el primero y el último
        if self.frente is None:
            self.frente = nuevo
            self.final = nuevo

        # Si ya existen elementos, se agrega al final
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    # Elimina y devuelve el estudiante que está al frente de la cola
    def desencolar(self):

        # Si la cola está vacía no hay nada que eliminar
        if self.frente is None:
            return None

        # Guardamos el estudiante que va a salir de la cola
        estudiante = self.frente.estudiante

        # El frente avanza al siguiente nodo
        self.frente = self.frente.siguiente

        # Si ya no quedan elementos, el final también se vuelve vacío
        if self.frente is None:
            self.final = None

        # Retornamos el estudiante eliminado
        return estudiante

    # Devuelve el estudiante que está primero en la cola
    def primero(self):

        # Si existe un elemento al frente, lo retorna
        if self.frente:
            return self.frente.estudiante

        # Si la cola está vacía retorna None
        return None

    # Verifica si la cola se encuentra vacía
    def esta_vacia(self):

        # Devuelve True si no hay elementos y False si existen
        return self.frente is None

    # Muestra todos los estudiantes almacenados en la cola
    def mostrar(self):

        # Empezamos desde el primer nodo
        actual = self.frente

        # Recorremos toda la cola hasta llegar al final
        while actual:

            # Mostramos el estudiante almacenado en cada nodo
            print(actual.estudiante)

            # Avanzamos al siguiente nodo
            actual = actual.siguiente

# Prueba de funcionamiento

cola = ColaEspera()

cola.encolar("Gabriel")
cola.encolar("Geovanny")
cola.encolar("Dayanara")
cola.encolar("Carlota")

print("Cola actual:")
cola.mostrar()

print("\nPrimer estudiante:")
print(cola.primero())

print("\nSe atendió a:")
print(cola.desencolar())

print("\nCola después de atender:")
cola.mostrar()
