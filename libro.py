# Semana 2 - Técnicas de programación
# Sistema de préstamo de libros

class Libro:

    # Constructor y atributos
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True

    # Método para mostrar los datos del libro
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"{self.titulo} | {self.autor} | {estado}")

    # Método para prestar un libro
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Préstamo registrado: {self.titulo}")
        else:
            print(f"{self.titulo} ya está prestado.")

    # Método para devolver un libro
    def devolver(self):
        if self.disponible:
            print(f"{self.titulo} ya está disponible.")
        else:
            self.disponible = True
            print(f"Devolución registrada: {self.titulo}")


# Programa principal
if __name__ == "__main__":

    # Creación de dos objetos
    libro1 = Libro("Huasipungo", "Jorge Icaza")
    libro2 = Libro("Cumandá", "Juan León Mera")

    # Mostrar información inicial
    print("Catálogo inicial")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    # Registrar un préstamo
    libro1.prestar()
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    # Registrar una devolución
    libro1.devolver()
    libro1.mostrar_informacion()