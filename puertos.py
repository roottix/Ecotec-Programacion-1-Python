#Simulacion de puertos

puertos=[22,80,443,21,3389,8080]

#Recorrer toda la lista de puertos
print("******** Lista de Puertos ********")
for puerto in puertos:
    print("Revisando puerto", puerto)

print("******** Clasificar los Puertos ********")
for puerto in puertos:
    if puerto == 22:
        print(puerto, "--> SSH")
    elif puerto ==80 or puerto ==8080:
        print(puerto, "--> HTTP")
    elif puerto==443:
        print(puerto, "--> HTTPS")
    elif puerto < 1024:
        print(puerto, "--> reservado")
    else:
        print(puerto, "--> Otro puerto")

#Los puerrtos menores que 1024 son puertos reservados: los usan servicios conocidos
#  del sistema
## 0 - 1023
## 1024 

print("******Alertas de Puertos******")
reservados=0

for puerto in puertos:
    if puerto == 21 or puerto==23:
        print("ALERTA: puerto inseguro",puerto)
        break
    if puerto < 1024:
        reservados +=1
    if puerto ==22:
        print(puerto, "-> SSH")
    elif puerto ==80 or puerto==8080:
        print(puerto, "-> HTTP")
    elif puerto ==443:
        print(puerto, "-> HTTPS")
    elif puerto < 1024:
        print(puerto, "-> resevado")
    else:
        print(puerto,"-> no comun")
else:
    print("Revision completa: sin puertos inseguros")
print("Numero de puertos reservados:", reservados)

    

