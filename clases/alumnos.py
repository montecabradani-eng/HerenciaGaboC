#se referencia la clase, tiene que ser con from, el archivo raiz punto la clase que queires referenciar, y luego pones import
# y la clase en individual
from clases.personas import Persona

class Alumno(Persona):
    def __init__(self):
        super().__init__()
        self.cuenta = ""
        
    def leerDatosAlumno(self):
        self.cuenta = input("Cuenta : ")
        
    def mostrarDatosAlumno(self):
        print(self.nombre)
        print(self.apellidos)
        print(self.cuenta)