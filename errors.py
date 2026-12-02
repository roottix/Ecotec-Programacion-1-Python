#texto_ingresado=input("Escribe tu numero favorito:")
#try:
#   numerofavorito= int(texto_ingresado)
#   print("Tu numero faqvorito multiplicado por 2 es: ",numerofavorito*2)
#except ValueError:
#    print("Esto no es un numero entero. ejemplo valido 7")

## ejercicio 2
#try:
 #   totalcuenta=float(input("Total de cuenta en dolares:"))
 #   numeroamigos=int(input("Entre cuantas personas se divide la cuenta?"))
#    pagoporpersona=totalcuenta/numeroamigos
#    print("Cada persona paga:",round(pagoporpersona,2),"dolares")
#except ValueError:
#    print("Error escribe solo  numeros (usa punto para decimales)")
#except ZeroDivisionError:
 #   print("Error: no se puede dividir la cuenta entre 0 personas")


try:
    notaestudiante=float(input("Ingresa la nota del estudiante (0 a 10):"))
except ValueError as detallerror:
    print("La nota debe ser un numero")
    print("Detalle tecnico:",detallerror)
else:
    if notaestudiante <0 or notaestudiante >10:
        print("La nota debe estar entre 0 y 10")
    elif notaestudiante >=7:
        print("Nota registrada:",notaestudiante,"-> APROBADO")
    else:
        print("Nota registrada:",notaestudiante,"-> REPROBADO")
finally:
    print("Fin del registro de notas")