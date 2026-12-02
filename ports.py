import socket # importo las herramientas para trabajar con sockets
conexion= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#Crear un socket nuevo y guarda en la variable
conexion.settimeout(0.5)
codigo_respuesta=conexion.connect_ex(("127.0.0.1",8080))
conexion.close

print("Codigo de respuesta", codigo_respuesta)
if(codigo_respuesta==0):
    print("El puerto 8080 esta Abierto")
else:
    print("El puerto 8080 esta cerrado")