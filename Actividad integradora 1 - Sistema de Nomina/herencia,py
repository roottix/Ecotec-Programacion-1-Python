#Herecia

class Persona:
    def __init__(self, nombre,cedula):
        self.nombre=nombre
        self.cedula=cedula
    def mostrar_datos(self):
        print(self.nombre)
        print(self.cedula)

class Estudiante(Persona): # Aqui indica que estudiante es la clase o hereda de Persona
    def __init__(self, nombre, cedula,carrera):
        super().__init__(nombre, cedula)
        self.carrera=carrera
    def estudiar(self):
        print(f"{self.nombre} Estudia {self.carrera}")

estudiante=Estudiante("Carlos","0919683434","Sistemas")
estudiante.estudiar()
estudiante.mostrar_datos()

