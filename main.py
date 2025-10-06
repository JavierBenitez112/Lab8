"""
Archivo Principal - Laboratorio 8 - Teoría de la Computación
Análisis de Complejidad de Algoritmos

Este archivo ejecuta todos los ejercicios del laboratorio:
- Ejercicio 1: Análisis de complejidad O(n² * log(n)) con profiling
- Ejercicio 2: Análisis de complejidad O(n) con profiling  
- Ejercicio 3: Análisis de complejidad O(n²) con profiling
- Ejercicio 4: Análisis de casos de búsqueda lineal
- Ejercicio 5: Análisis de enunciados verdaderos/falsos
"""

import sys
import os

# Importar todos los módulos de ejercicios
from ejercicio1 import ejecutar_ejercicio1
from ejercicio2 import ejecutar_ejercicio2
from ejercicio3 import ejecutar_ejercicio3
from ejercicio4 import ejecutar_ejercicio4
from ejercicio5 import ejecutar_ejercicio5

def mostrar_menu():
    """
    Muestra el menú de opciones
    """
    print("\n" + "="*60)
    print("LABORATORIO 8 - TEORÍA DE LA COMPUTACIÓN")
    print("ANÁLISIS DE COMPLEJIDAD DE ALGORITMOS")
    print("="*60)
    print()
    print("Seleccione el ejercicio a ejecutar:")
    print("1. Ejercicio 1 - Complejidad O(n² * log(n))")
    print("2. Ejercicio 2 - Complejidad O(n)")
    print("3. Ejercicio 3 - Complejidad O(n²)")
    print("4. Ejercicio 4 - Análisis de búsqueda lineal")
    print("5. Ejercicio 5 - Enunciados verdaderos/falsos")
    print("6. Ejecutar TODOS los ejercicios")
    print("0. Salir")
    print()

def ejecutar_todos():
    """
    Ejecuta todos los ejercicios en secuencia
    """
    print("\n" + "="*80)
    print("EJECUTANDO TODOS LOS EJERCICIOS")
    print("="*80)
    
    try:
        # Ejercicio 1
        print("\n" + "="*60)
        ejecutar_ejercicio1()
        
        # Ejercicio 2
        print("\n" + "="*60)
        ejecutar_ejercicio2()
        
        # Ejercicio 3
        print("\n" + "="*60)
        ejecutar_ejercicio3()
        
        # Ejercicio 4
        print("\n" + "="*60)
        ejecutar_ejercicio4()
        
        # Ejercicio 5
        print("\n" + "="*60)
        ejecutar_ejercicio5()
        
        print("\n" + "="*80)
        print("TODOS LOS EJERCICIOS COMPLETADOS EXITOSAMENTE")
        print("="*80)
        
    except Exception as e:
        print(f"\nError al ejecutar los ejercicios: {e}")
        print("Verifique que todos los archivos estén presentes y las dependencias instaladas.")

def main():
    """
    Función principal del programa
    """
    while True:
        mostrar_menu()
        
        try:
            opcion = input("Ingrese su opción (0-6): ").strip()
            
            if opcion == "0":
                print("\n¡Gracias por usar el programa! ¡Hasta luego!")
                break
            elif opcion == "1":
                print("\n" + "="*60)
                ejecutar_ejercicio1()
            elif opcion == "2":
                print("\n" + "="*60)
                ejecutar_ejercicio2()
            elif opcion == "3":
                print("\n" + "="*60)
                ejecutar_ejercicio3()
            elif opcion == "4":
                print("\n" + "="*60)
                ejecutar_ejercicio4()
            elif opcion == "5":
                print("\n" + "="*60)
                ejecutar_ejercicio5()
            elif opcion == "6":
                ejecutar_todos()
            else:
                print("\n❌ Opción inválida. Por favor, ingrese un número del 0 al 6.")
                
        except KeyboardInterrupt:
            print("\n\n⚠️  Programa interrumpido por el usuario.")
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")
            print("Por favor, intente nuevamente.")
        
        # Pausa antes de mostrar el menú nuevamente
        if opcion != "0":
            input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    # Verificar dependencias
    try:
        import matplotlib.pyplot as plt
        import numpy as np
    except ImportError as e:
        print("❌ Error: Faltan dependencias necesarias.")
        print("Por favor, instale las dependencias con:")
        print("pip install matplotlib numpy")
        print(f"Error específico: {e}")
        sys.exit(1)
    
    # Ejecutar programa principal
    main()
