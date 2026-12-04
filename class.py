
class Persona:
    def __init__(self,nombre,edad,correo,cedula,direccion):
        self.nombre=nombre
        self.edad=edad
        self.correo=correo
        self.cedula=cedula
        self.direccion=direccion

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Correo: {self.correo}")
        print(f"Cedula: {self.cedula}")
        print(f"Direccion: {self.direccion}")

    def actualizar_direccion(self,nueva_direccion):
       self.direccion=nueva_direccion

    #def validar_cedula(self):
     #   if len(self.cedula) == 10 and self.cedula.isdigit():
     #       print("El formato es correcto")
      #  else:
      #      print("Formato incorrecto")

    def validar_cedula(self):
        cedula = str(self.cedula).strip()

        # 1. Validar longitud y que sean solo números
        if len(cedula) != 10 or not cedula.isdigit():
            print("Formato incorrecto: debe tener 10 dígitos numéricos.")
            return False

        # 2. Validar código de provincia (01-24 o 30)
        provincia = int(cedula[0:2])
        if not ((1 <= provincia <= 24) or provincia == 30):
            print("Cédula inválida: código de provincia incorrecto.")
            return False

        # 3. Validar tercer dígito (menor a 6 para personas naturales)
        tercer_digito = int(cedula[2])
        if tercer_digito >= 6:
            print("Cédula inválida: tercer dígito no corresponde a persona natural.")
            return False

        # 4. Validar dígito verificador (Algoritmo Módulo 10)
        coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
        suma = 0

        for i in range(9):
            valor = int(cedula[i]) * coeficientes[i]
            if valor >= 10:
                valor -= 9
            suma += valor

        digito_verificador = int(cedula[9])
        decena_superior = ((suma + 9) // 10) * 10
        resultado = decena_superior - suma

        if resultado == 10:
            resultado = 0

        if resultado == digito_verificador:
            print("La cédula es válida.")
            return True
        else:
            print("Cédula inválida: el dígito verificador no coincide.")
            return False
    
                         
#persona1=Persona("Carlos",20,"hola@gmail.com","121218724382","Guayaquil")
#print(persona1.nombre)
#print(persona1.edad)
#persona1.validar_cedula()  #no me valida la cedula
#persona1.mostrar_datos()
#persona1.actualizar_direccion("Daule")
#persona1.mostrar_datos()

nombre=input("Ingrese Nombre: ")
edad=input("Ingrese su Edad: ")
correo=input("Ingresar Correo: ")
cedula=input("Ingrese Cedula: ")
direccion=input("Ingrese Direccion: ")

##persona1=Persona(nombre,edad,correo,cedula,direccion)
##persona1.validar_cedula()
##persona1.validar_cedula()
##persona1.mostrar_datos()

# Creamos la persona con una cédula vacía inicialmente
persona1 = Persona(nombre, edad, correo, "", direccion)

# Pedimos la cédula hasta que sea válida
while True:
    cedula_ingresada = input("Ingrese Cédula: ")
    persona1.cedula = cedula_ingresada
    if persona1.validar_cedula():
        break
    print("Por favor, intente nuevamente.\n")

persona1.mostrar_datos()