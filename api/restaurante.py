##consulta API
import requests

try:
    ##Menu de sistema
    print("************RESTAURANTE*****************")
    print("1. Plato del Dia: ")
    print("2. Buscar Plato: ")
    opcion= input("Seleccion un opcion: ")

    if opcion== "1":
        url= "https://www.themealdb.com/api/json/v1/1/random.php"
    elif opcion=="2":
        nombre=input("Ingrese nombre de plato: ")
        url=f"https://www.themealdb.com/api/json/v1/1/search.php?s={nombre}"
  
    else:
        print("Opcion incorrecto")
        exit()

    respuesta = requests.get(url,timeout=10)

    print("Codigo de estado:",respuesta.status_code)

    respuesta.raise_for_status()

    datos=respuesta.json()

    if datos["meals"] is None:
        print("No se encontraron platos")
        exit()

    if opcion=="2":
        print("************PLATO ENCONTRADO*****************")
        for index, comida in enumerate(datos["meals"],start=1):
            print(index, comida["strMeal"])

    plato=datos["meals"][0]

    print("Plato:",plato["strMeal"])
    print("Categoria:",plato["strCategory"])
    print("Pais:",plato["strArea"])

    print("*************INGREDIE3NTES+++++++++++++++++")
    for index in range(1,20):
        ingrediente=plato[f"strIngredient{index}"]
        if ingrediente:
            print(ingrediente)

except requests.exceptions.Timeout:
    print("La API tarda demasiado en responder")

except requests.exceptions.ConnectionError:
    print("La API tiene error en la conexion")

except requests.exceptions.HTTPError as error:
    print("La API respondio con error",error)