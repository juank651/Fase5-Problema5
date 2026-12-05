#=======================================
#NOMBRE DEL ESTUDIANTE:Juan Carlos Nandar Miramag
#GRUPO:586
#PROGRAMA:Ingenieria Electronica
#CODIGO FUENTE:Autoria Propia
#========================================

#Programa para calcular las horas trabajadas
#Problema 5 - Fase 5
# Función de dos propósitos: calcular total de horas y clasificar jornada
def evaluar_jornada(matriz_recursos):
    print("\n--- REPORTE SEMANAL DE HORAS ---")
    for recurso in matriz_recursos:
        nombre = recurso[0]
        # Sumamos las horas desde la posición 1 hasta la 5 (Lunes a Viernes)
        total_horas = sum(recurso[1:6])
        
        # Clasificación de la jornada
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"
            
        print(f"Recurso: {nombre} | Total horas: {total_horas} | Clasificación: {clasificacion}")

# Función principal para capturar los datos de los 4 recursos
def main():
    matriz = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    print("Registro de horas laborales (4 recursos)")
    
    for i in range(4):
        print(f"\nDatos del recurso #{i + 1}:")
        nombre = input("Ingrese el nombre del recurso: ")
        fila_recurso = [nombre]
        
        for dia in dias:
            while True:
                try:
                    horas = float(input(f"  Horas trabajadas el {dia}: "))
                    if horas >= 0:
                        fila_recurso.append(horas)
                        break
                    else:
                        print("  Por favor, ingrese un número positivo.")
                except ValueError:
                    print("  Entrada inválida. Ingrese un valor numérico.")
                    
        matriz.append(fila_recurso)
    
    # Llamamos a la función que procesa y muestra los resultados
    evaluar_jornada(matriz)

# Ejecución del programa
if __name__ == "__main__":
    main()

