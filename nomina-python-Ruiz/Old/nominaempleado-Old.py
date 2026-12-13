## Sistema de Nomina Empleado
#Nombre del archivo: nomina_main.py
#Autor: Jhonatan Ruiz <rootti@icloud.com>
#Creado: 2026-12-09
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
        print(f"Cedula: {self.cedula}")
        print(f"Cargo: {self.cargo}")
        print(f"Sueldo base mensual (USD): {self.sueldo_base}")
        print(f"Horas extra trabajadas en el mes: {self.horas_extra_mes}")
        print(f"Bono adicional (USD, puede ser 0): {self.bono_adicional}")
        print(f"Anticipos o préstamos a descontar (USD): {self.anticipos_prestamos}")

## 4.2 Validación de la cédula (dígito verificador)
    def validar_cedula(self):
        cedula = str(self.cedula).strip()
        if len(cedula) != 10 or not cedula.isdigit():   ## Valida longitud 10 caracteres y que sean solo números
            print("Formato incorrecto: debe tener 10 dígitos numéricos.")
            return False
        
        provincia = int(cedula[0:2]) ## Valida código de provincia (01-24 o 30 para ecuatorianos registrados en el exterior)
        if not ((1 <= provincia <= 24) or provincia == 30):
            print("Cédula inválida: código de provincia incorrecto.")
            return False
        
        tercer_digito = int(cedula[2]) # Valida el tercer dígito debe ser menor que 6
        if tercer_digito >= 6:
            print("Cédula inválida: tercer dígito no corresponde a persona natural.")
            return False

        coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]  ## Valida dígito verificador 
        suma = 0

        for i in range(9):
            valor = int(cedula[i]) * coeficientes[i]  ## Los nueve primeros dígitos se multiplican, en orden, por los coeficientes
            if valor >= 10: ## es mayor que 9, se le resta 9
                valor -= 9
            suma += valor ## se suman los nueve resultados

        digito_verificador = int(cedula[9])    ## décimo dígito de la cédula y convertido a número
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
        valor_hora_normal = self.sueldo_base / 240  # Cálculo de hora normal (240 horas al mes en Ecuador) y recargo del 50% (1.5)
        pago_horas_extra = self.horas_extra_mes * (valor_hora_normal * 1.5) 
        total_ingresos = self.sueldo_base + pago_horas_extra + self.bono_adicional
        aporte_iess = total_ingresos * 0.0945 # Aporte personal al IESS (9.45% sobre ingresos gravables)
        total_egresos = aporte_iess + self.anticipos_prestamos
        sueldo_liquido = total_ingresos - total_egresos

        return {
            "pago_horas_extra": pago_horas_extra,
            "total_ingresos": total_ingresos,
            "aporte_iess": aporte_iess,
            "total_egresos": total_egresos,
            "sueldo_liquido": sueldo_liquido
        }

    def rango_empleado(self, sueldo_liquido):
        if sueldo_liquido < 500:
            return "Rango bajo, menos de 500 USD"
        elif sueldo_liquido <= 1000:
            return "Rango medio, de 500 a 1000 USD"
        else:
            return "Rango alto, más de 1000 USD"


    def imprimir_rol_pagos(self):
        if not self.validar_cedula():
            print("No se puede generar el rol de pagos: cédula inválida.\n")
            return

        nomina = self.calcular_nomina()
        print("\n--- ROL DE PAGOS ---")
        self.mostrar_datos_empleado()
        print("-" * 30)
        print(f"(+) Pago por horas extra:  ${nomina['pago_horas_extra']:.2f}")
        print(f"(=) Total Ingresos:        ${nomina['total_ingresos']:.2f}")
        print(f"(-) Aporte IESS (9.45%):   ${nomina['aporte_iess']:.2f}")
        print(f"(-) Anticipos/Préstamos:   ${self.anticipos_prestamos:.2f}")
        print(f"(=) Total Egresos:         ${nomina['total_egresos']:.2f}")
        print("-" * 30)
        print(f"LÍQUIDO A RECIBIR:         ${nomina['sueldo_liquido']:.2f}\n")


nombre_empleado=input("Nombre de empleado: ")
cargo=input("Cargo: ")
sueldo_base=input("Sueldo base mensual (USD): ")
horas_extra_mes=input("Horas extra trabajadas en el mes: ")
bono_adicional=input("Bono adicional (USD, puede ser 0): ")
anticipos_prestamos=input("Anticipos o préstamos a descontar (USD): ")

# 2. Crear el objeto ahora que todas las variables existen
Empleado_ingreso = nominaEmpleado(
    nombre_empleado, "", cargo, sueldo_base, horas_extra_mes, bono_adicional, anticipos_prestamos
)

# 3. Pedir y validar la cédula
while True:
    cedula_ingresada = input("Ingrese Cédula: ")
    Empleado_ingreso.cedula = cedula_ingresada
    if Empleado_ingreso.validar_cedula():
        break
    print("Por favor, intente nuevamente.\n")

Empleado_ingreso.mostrar_datos_empleado()

# 4. Imprimir el rol de pagos final
#Empleado_nomina_ingreso.imprimir_rol_pagos()