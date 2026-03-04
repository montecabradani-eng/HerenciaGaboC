#Hay que referenciar siempre la clase al inicio
from clases.alumnos import Alumno
from clases.profesores import Profesor

def menu_principal():
    
    while True:
        print("****Menú****")
        print("1. Herencia simple")
        print("2. Herencia múltiple")
        print("3. Salir")
        op = int(input("Ingrese la opción deseada : "))
        match(op):
            case 1:
                alumno = Alumno()
                alumno.leerDatosPersona()
                alumno.leerDatosAlumno()
                alumno.mostrarDatosPersona
                alumno.mostrarDatosAlumno()
                prof = Profesor()
                prof.leerDatosProfesor()
                prof.mostrarDatosProfesor()
            
            case 2:
                pass
            
            case 3:
                print("Hasta pronto")
                break
            
            case _:
                print("Ingresa un número válido")
                