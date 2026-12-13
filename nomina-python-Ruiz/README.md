*** Sistema de Nómina v1.0 ***
Primera versión funcional de un sistema de cálculo de nómina desarrollado en Python para la asignatura de Programación I. Permite ingresar los datos de un empleado, validar su cédula ecuatoriana y calcular su rol de pagos mensual aplicando las reglas establecidas de actividad integradora 1.

Alcance de la Versión 1.0
Esta versión incluye las funciones básicas para ingresar, validar y procesar la información de un empleado mediante la consola.

Funcionalidades principales
 - Registro de empleados: Ingreso de datos personales y salariales de un empleado por ejecución.
 - Validación de cédula: Verifica los 10 dígitos, el código de provincia (01-24 o 30), el tercer dígito menor a 6 y el dígito verificador mediante el método módulo 10.
 - Manejo de errores: Uso de try/except ValueError para evitar errores al ingresar datos numéricos incorrectos.

Validaciones de datos
 - El sueldo base debe ser mayor a $0.
 - Las horas extras deben ser números enteros entre 0 y 60 al mes.
 - El bono adicional debe ser mayor o igual a $0.
 - Los anticipos y préstamos no pueden superar el total de ingresos.

Cálculo del rol de pagos
 - Jornada mensual de referencia de 240 horas.
 - Recargo del 50% por cada hora extra (1.5x).
 - Descuento del aporte personal al IESS del 9.45%.
 - Cálculo de ingresos, descuentos y sueldo neto a recibir.
 - Clasificación salarial

El sistema clasifica automáticamente el sueldo base en tres categorías:
 Bajo: Menor a $500.
 Medio: Entre $500 y $1000.
 Alto: Mayor a $1000.

Limitaciones conocidas (v1.0)
 - Solo permite registrar y calcular la nómina de un empleado por ejecución.
 - No guarda la información en archivos ni bases de datos. Los datos se pierden al cerrar el programa.

Versión: 1.0
Lenguaje: Python
Asignatura: Programación I
Autor: Jhonatan Ruiz