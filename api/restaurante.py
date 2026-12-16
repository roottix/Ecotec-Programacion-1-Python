##consulta API

import requests


url= "https://www.themealdb.com/api/json/v1/1/random.php"


try:
    respuesta = requests.get(url,timeout=10)

    print("Codigo de estado:",respuesta.status_code)

    respuesta.raise_for_status()

    datos=respuesta.json()

    plato=datos["meals"][0]

    print("Plato:",plato["strMeal"])
    print("Categoria:",plato["strCategory"])
    print("Pais:",plato["strArea"])

except requests.exceptions.Timeout:
    print("La API tarda demasiado en responder")

except requests.exceptions.ConnectionError:
    print("La API tiene error en la conexion")

except requests.exceptions.HTTPError as error:
    print("La API respondio con error",error)


