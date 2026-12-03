## Funciones
#def saludar():
#    print("Hola bienvenido")

## Llamar a saludar
#saludar()

#def mostrar_menu():
#    print("1- Registrar usuarios")
#    print("2- Consultar usuarios")
#   print("3- Eliminar usuario")
 #   print("4- Salir")

#mostrar_menu()

#def ingresar_numero():
 #   try:
#        numero=int(input("Ingresar numero:"))
 #       print ("Numero ingresado:",numero)
 #   except ValueError:
#      print("Error: Debe ingresar un numeor enter234o")
#ingresar_numero()

def calcular_promedio(nota1, nota2, nota3):
    try:
        nota1=float(nota1)
        nota2=float(nota2)
        nota3=float(nota3)
        promedio =(nota1+nota2+nota3) /3
        print(f"Promedio: {promedio:.2f}")
        if promedio >=7:
            print("Aprobado")
        else:
            print("Reprobado")
    except ValueError:
        print("Error las notas deben ser numeros!!")

calcular_promedio(8,9,7)
calcular_promedio(6,"Hola",10)