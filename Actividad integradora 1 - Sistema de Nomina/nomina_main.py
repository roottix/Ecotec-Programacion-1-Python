
## Sistema Nomina empleado  ###

class Empleado_nomina:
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

    def validar_cedula(self):
        cedula = str(self.cedula).strip()

        # 1. Validar longitud y que sean solo números
        if len(cedula) != 10 or not cedula.isdigit():
            print("Formato incorrecto: debe tener 10 dígitos numéricos.")
            return False

        # 2. Validar código de provincia (01-24 o 30)
        provincia = int(cedula[0:2])
        if not ((1 <= provincia <= 24) or provincia == 30):
            print("Cédula inválida: código de provincia incorrecto.")
            return False

        # 3. Validar tercer dígito (menor a 6 para personas naturales)
        tercer_digito = int(cedula[2])
        if tercer_digito >= 6:
            print("Cédula inválida: tercer dígito no corresponde a persona natural.")
            return False

        # 4. Validar dígito verificador (Algoritmo Módulo 10)
        coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
        suma = 0

        for i in range(9):
            valor = int(cedula[i]) * coeficientes[i]
            if valor >= 10:
                valor -= 9
            suma += valor

        digito_verificador = int(cedula[9])
        decena_superior = ((suma + 9) // 10) * 10
        resultado = decena_superior - suma

        if resultado == 10:
            resultado = 0

        if resultado == digito_verificador:
            print("La cédula es válida.")
            return True
        else:
            print("Cédula inválida: el dígito verificador no coincide.")
            return False

    def calcular_nomina(self):
            # Cálculo de hora normal (240 horas al mes en Ecuador) y recargo del 50% (1.5)
            valor_hora_normal = self.sueldo_base / 240
            pago_horas_extra = self.horas_extra_mes * (valor_hora_normal * 1.5)
            
            total_ingresos = self.sueldo_base + pago_horas_extra + self.bono_adicional
            
            # Aporte personal al IESS (9.45% sobre ingresos gravables)
            aporte_iess = total_ingresos * 0.0945
            total_egresos = aporte_iess + self.anticipos_prestamos
            
            sueldo_liquido = total_ingresos - total_egresos

            return {
                "pago_horas_extra": pago_horas_extra,
                "total_ingresos": total_ingresos,
                "aporte_iess": aporte_iess,
                "total_egresos": total_egresos,
                "sueldo_liquido": sueldo_liquido
            }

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
##cedula=input("Número de cédula: ")
cargo=input("Cargo: ")
sueldo_base=input("Sueldo base mensual (USD): ")
horas_extra_mes=input("Horas extra trabajadas en el mes: ")
bono_adicional=input("Bono adicional (USD, puede ser 0): ")
anticipos_prestamos=input("Anticipos o préstamos a descontar (USD): ")

# 2. Crear el objeto ahora que todas las variables existen
Empleado_nomina_ingreso = Empleado_nomina(
    nombre_empleado, "", cargo, sueldo_base, horas_extra_mes, bono_adicional, anticipos_prestamos
)

# 3. Pedir y validar la cédula
while True:
    cedula_ingresada = input("Ingrese Cédula: ")
    Empleado_nomina_ingreso.cedula = cedula_ingresada
    if Empleado_nomina_ingreso.validar_cedula():
        break
    print("Por favor, intente nuevamente.\n")

Empleado_nomina_ingreso.mostrar_datos_empleado()

# 4. Imprimir el rol de pagos final
#Empleado_nomina_ingreso.imprimir_rol_pagos()