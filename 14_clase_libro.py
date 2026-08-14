from subprocess import run
run("cls", shell=True) 

class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def resumen(self):
        return f"{self.titulo}, de {self.autor} ({self.paginas} paginas)"


libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)


print("Resumen libros <3")
print(libro1.resumen())
print(libro2.resumen())