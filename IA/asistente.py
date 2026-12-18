import requests

URL_OLLAMA = "http://localhost:11434/api/generate"
MODELO_IA="llama3.2"

print("************Asistente de IA************")
print("Escribe Salir para terminar.")

while True:
    pregunta= input("Tu pregunta: ")

    if pregunta.lower() == "salir":
        print("Hasta luego")
        break
    if pregunta.strip()=="":
        continue
    print("Consultando con la IA, espere un momento....")

    try:
        respuesta=requests.post(URL_OLLAMA,json={"model":MODELO_IA,"prompt":pregunta,"stream":False},timeout=180)
        datos_respuesta= respuesta.json()

        if "error" in respuesta:
            print("La IA respondio con un error: ",datos_respuesta["error"])
            print("Prueba en la terminal: ollama Pull", MODELO_IA)
        else:
            print("IA,",datos_respuesta["response"])

    except requests.Exception.ConnectionError:
        print("No se pudo conectar con la IA")
    except requests.exceptions.Timeout:
        print("LA IA tardo en responder... intenta de nuevo")

