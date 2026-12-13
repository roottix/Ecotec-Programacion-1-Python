
#OpenCv programa que permite abrir la camara y elegir un filtro
import cv2

class Camara:
    def __init__(self,nombre_ventana):
        self.nombre_ventana=nombre_ventana
        #Filtro pabre recibe una foto
    def procesar(self,imagen):
       return imagen

    def iniciar(self):
        camara=cv2.VideoCapture(0)

        if not camara.isOpened():
            print("No se pudo abrir la camara")
            return
        print("Haz clic en la ventana y presiona q para salir")

        while True:
            #tomamos un foto se lee y dice si funciona o no
            se_leyo, imagen=camara.read()
            #Si no se pudo tomar la foto
            if not se_leyo:
                break #salimos del ciclo
            #aplicamos filtro
            imagen_final= self.procesar(imagen)
            #mostar foto en la ventana
            cv2.imshow(self.nombre_ventana,imagen_final)

            #si el usuario presiono la tecla q
            if cv2.waitKey(1)== ord("q"):
                #salimos del ciclo
                break
            #apagar camara
            camara.release()
            #cerrar ventana
            cv2.destroyAllWindows()


#Clase hija que hereda todo de camara
class CamaraEspejo(Camara):
    #sobreescribe el filtro del padre
    def procesar(self,imagen):
        return cv2.flip(imagen,1)
        
class CamaraGris(Camara):
    def procesar(self,imagen):
        return cv2.cvtColor(imagen,cv2.COLOR_BAYER_BG2GRAY)


#menu

print("1. Normal")
print("2. Espejo")
print("3. Blanco y Negro")
print("4. Bordes")
print("5. Detector de rostros")
opcion= input("Elije un filtro: ")

if opcion =='2':
    camara_elejida=CamaraEspejo("Espejo")
elif opcion =='3':
    camara_elejida=CamaraGris("Gris")
else:
    camara_elejida=Camara("Normal")

camara_elejida.iniciar()
