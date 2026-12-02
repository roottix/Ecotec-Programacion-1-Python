# Programa: valor de inscripción a un curso
nombre = input("Nombre del participante: ")
horas = int(input("Horas del curso: "))
valor_hora = 12
materiales = 15
total = (horas * valor_hora) + materiales
print("Participante:", nombre)
print("Total a pagar:", total)