## Sistema de Nomina Empleado
#Nombre del archivo: nominaempleado-Ruiz_v1.0.py
#Autor: Jhonatan Ruiz <rootti@icloud.com>
#Creado: 2026-12-09
#Version: 1.0
#Modificado: 2026-12-12

## 4.1 Ingreso de datos
class nominaEmpleado:
  def __init__(self,nombre_empleado,cedula,cargo,sueldo_base,horas_extra_mes,bono_adicional,anticipos_prestamos):
          self.nombre_empleado=nombre_empleado
          self.cedula=str(cedula).strip()
          self.cargo=cargo
          self.sueldo_base=float(sueldo_base)
          self.horas_extra_mes=int(horas_extra_mes)
          self.bono_adicional=float(bono_adicional)
          self.anticipos_prestamos=float(anticipos_prestamos)

  def mostrar_datos_empleado(self):
    print(f"Nombre de empleado: {self.nombre_empleado}")
    print(f"Cédula: {self.cedula}")
    print(f"Cargo: {self.cargo}")
    print(f"Sueldo base mensual (USD): ${self.sueldo_base:.2f}")
    print(f"Horas extra trabajadas en el mes: {self.horas_extra_mes}")
    print(f"Bono adicional (USD): ${self.bono_adicional:.2f}")
    print(f"Anticipos o préstamos (USD): ${self.anticipos_prestamos:.2f}")

  ## 4.2 Validación de la cédula (dígito verificador)
  def validar_cedula(self):
    cedula = str(self.cedula).strip()
    if len(cedula) != 10 or not cedula.isdigit():  ## Valida longitud 10 caracteres y que sean solo números
      print("Formato incorrecto: debe tener 10 dígitos numéricos.")
      return False

    provincia = int(cedula[0:2])  
    if not ((1 <= provincia <= 24) or provincia == 30):   ## Valida código de provincia (01-24 o 30 para ecuatorianos registrados en el exterior)
      print("Cédula inválida: código de provincia incorrecto.")
      return False

    tercer_digito = int(cedula[2])  
    if tercer_digito >= 6: # Valida el tercer dígito debe ser menor que 6
      print("Cédula inválida: tercer dígito no corresponde a persona natural.")
      return False

    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0

    for i in range(9):
      valor = int(cedula[i]) * coeficientes[i] ## Los nueve primeros dígitos se multiplican, en orden, por los coeficientes
      if valor >= 10:  ## es mayor que 9, se le resta 9
        valor -= 9
      suma += valor  ## se suman los nueve resultados

    digito_verificador = int(cedula[9])   ## décimo dígito de la cédula y convertido a número
    decena_superior = ((suma + 9) // 10) * 10  ## residuo de dividir la suma para 10
    resultado = decena_superior - suma  ## el dígito verificador es 10 menos el residuo

    if resultado == 10:
      resultado = 0   ## si el residuo es 0, el dígito verificador es 0

    if resultado == digito_verificador: ## dígito obtenido es igual al décimo dígito de la cédula
      print("La cédula es válida.")
      return True
    else:
      print("Cédula inválida: el dígito verificador no coincide.")
      return False

  ## 4.3 Cálculos
  def calcular_nomina(self):
    valor_hora_normal = self.sueldo_base / 240 # 240 horas al mes en Ecuador y recargo del 50%
    pago_horas_extra = self.horas_extra_mes * (valor_hora_normal * 1.5)
    total_ingresos = self.sueldo_base + pago_horas_extra + self.bono_adicional
    aporte_iess = total_ingresos * 0.0945  # Aporte personal al IESS (9.45% sobre ingresos gravables)
    total_egresos = aporte_iess + self.anticipos_prestamos
    sueldo_liquido = total_ingresos - total_egresos

    return {
        "pago_horas_extra": pago_horas_extra,
        "total_ingresos": total_ingresos,
        "aporte_iess": aporte_iess,
        "total_egresos": total_egresos,
        "sueldo_liquido": sueldo_liquido,
    }

  ## 4.4 Clasificar al empleado según su sueldo neto
  def rango_empleado(self, sueldo_liquido):
    if sueldo_liquido < 500:
      return "Rango bajo (menos de 500 USD)"
    elif sueldo_liquido <= 1000:
      return "Rango medio (de 500 a 1000 USD)"
    else:
      return "Rango alto (más de 1000 USD)"

  def imprimir_rol_pagos(self):
    if not self.validar_cedula():
      print("No se puede generar el rol de pagos: cédula inválida.\n")
      return

    nomina = self.calcular_nomina()
    clasificacion = self.rango_empleado(nomina["sueldo_liquido"])

    print("\n" + "=" * 40)
    print("              ROL DE PAGOS")
    print("=" * 40)
    self.mostrar_datos_empleado()
    print("-" * 40)
    print(f"(+) Pago por horas extra:  ${nomina['pago_horas_extra']:.2f}")
    print(f"(=) Total Ingresos:        ${nomina['total_ingresos']:.2f}")
    print(f"(-) Aporte IESS (9.45%):   ${nomina['aporte_iess']:.2f}")
    print(f"(-) Anticipos/Préstamos:   ${self.anticipos_prestamos:.2f}")
    print(f"(=) Total Egresos:         ${nomina['total_egresos']:.2f}")
    print("-" * 40)
    print(f"LÍQUIDO A RECIBIR:         ${nomina['sueldo_liquido']:.2f}")
    print(f"CLASIFICACIÓN:             {clasificacion}")
    print("=" * 40 + "\n")

# 4.4 Validaciones con condicionales y manejo de errores
# --- Funciones auxiliares de validación con try/except (ValueError) ---
def pedir_texto(mensaje):
  while True:
    texto = input(mensaje).strip()
    if texto:
      return texto
    print("Error: Este campo no puede quedar vacío.")

def pedir_numero(mensaje, tipo_dato, condicion, error_rango):
  while True:
    try:
      valor = tipo_dato(input(mensaje))
      if condicion(valor):
        return valor
      else:
        print(f"Error: {error_rango}")
    except ValueError:
      print(
          "Error: Entrada inválida. Por favor escriba un número válido, no"
          " letras."
      )

# --- Ejecución Principal ---
print("=== REGISTRO DE NÓMINA EMPLEADO ===")
nombre_empleado = pedir_texto("Nombre de empleado: ")
cargo = pedir_texto("Cargo: ")

sueldo_base = pedir_numero(        ## Valida el sueldo base debe ser mayor que 0
    "Sueldo base mensual (USD): ",
    float,
    lambda x: x > 0,
    "El sueldo base debe ser mayor que 0.",
)
horas_extra_mes = pedir_numero(     ## Valida las horas extra no pueden ser negativas ni superar 60 en el mes 
    "Horas extra trabajadas en el mes: ",
    int,
    lambda x: 0 <= x <= 60,
    "Las horas extra deben ser un número entero entre 0 y 60.",
)

bono_adicional = pedir_numero(    ## Valida los anticipos no pueden ser mayores que el total de ingresos
    "Bono adicional (USD, puede ser 0): ",
    float,
    lambda x: x >= 0,
    "El bono adicional no puede ser negativo.",
)

#Ingreso el objeto temporalmente con anticipos en 0 para usar calcular_nomina()
Empleado_ingreso = nominaEmpleado(
    nombre_empleado, "", cargo, sueldo_base, horas_extra_mes, bono_adicional, 0
)

# Obtenemos el total de ingresos real desde el propio método de la clase
total_ingresos_actual = Empleado_ingreso.calcular_nomina()["total_ingresos"]

# Valido anticipos (no negativos y no mayores al total de ingresos)
anticipos_prestamos = pedir_numero(
    "Anticipos o préstamos a descontar (Máx."
    f" ${total_ingresos_actual:.2f}): ",
    float,
    lambda x: 0 <= x <= total_ingresos_actual,
    (
        "Los anticipos no pueden ser negativos ni superar el total de ingresos"
        f" (${total_ingresos_actual:.2f})."
    ),
)

Empleado_ingreso.anticipos_prestamos = anticipos_prestamos

while True:  ## Solicita y validar la cédula
  cedula_ingresada = input("Ingrese Cédula: ")
  Empleado_ingreso.cedula = cedula_ingresada
  if Empleado_ingreso.validar_cedula():
    break
  print("Por favor, intente nuevamente.\n")

# Imprimir el rol de pagos final
Empleado_ingreso.imprimir_rol_pagos()
# Pausa antes de salir 
input("Presiona la tecla Enter para salir...")