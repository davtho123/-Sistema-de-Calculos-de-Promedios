# Inicio del Programa
 
 
# Título del Programa
print("          COLEGIO REGIONAL DEL NORTE.          ")
print("==============================================")
print("       Sistema de Calculos de Promedios       ")
print("")
 
# Declaración de Variables
nota = 0
numNota = 0
promedio= 0
acumulado = 0
continuar = "S"
 
# Captura de Valores
print ("Proceso de Captura de Notas: ")
print("-----------------------------------------------------------")
while continuar == "S":
 numNota += 1
 nota=float(input(f"\nIntroduzca la Nota No.{numNota} : "))
 acumulado = acumulado + nota
 promedio = acumulado/numNota
 print(f"Total de la suma de las notas: {acumulado}")
 print(f"Total del promedio final es: {promedio}")
 continuar = input("Desea capturar otra nota S/N: ").upper()
 
print("------------------------------------------------------------")
 
# Cálculos y Procesos
if promedio >=3:
  resultado = "APROBADO"
 
else:
  resultado = "REPROBADO"
print("============================================================")
 
# Retorno de Resultados
print("Fin del proceso de captura de notas")
print(f"\n su resultado trimestral es: {resultado}")
print("============================================================")
 
# Fin del Programa
print("este programa a finalizado")