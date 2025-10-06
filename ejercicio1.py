"""
Ejercicio No. 1 - Análisis de Complejidad y Profiling

Programa original en C:
void function (int n) {
    int i, j, k, counter = 0;
    for (i = n/2; i <= n; i++) {
        for (j = 1; j+n/2 <= n; j++) {
            for (k = 1; k <= n; k = k*2) {
                counter++;
            }
        }
    }
}

a) Análisis de complejidad:
- Primer bucle: i va de n/2 a n, entonces ejecuta n - n/2 + 1 = n/2 + 1 veces
- Segundo bucle: j va de 1 a n/2 (porque j+n/2 <= n), entonces ejecuta n/2 veces
- Tercer bucle: k va de 1 a n multiplicando por 2, entonces ejecuta log₂(n) veces

Complejidad total: O((n/2 + 1) * (n/2) * log₂(n)) = O(n² * log(n))
"""

import time
import matplotlib.pyplot as plt
import numpy as np

def function_ejercicio1(n):
    """
    Implementación del programa del ejercicio 1
    """
    counter = 0
    
    # Primer bucle: i va de n/2 a n
    for i in range(n//2, n + 1):
        # Segundo bucle: j va de 1 a n/2 (j+n/2 <= n)
        for j in range(1, n//2 + 1):
            # Tercer bucle: k va de 1 a n multiplicando por 2
            k = 1
            while k <= n:
                counter += 1
                k *= 2
    
    return counter

def medir_tiempo_ejercicio1(n):
    """
    Mide el tiempo de ejecución para un valor de n dado
    """
    start_time = time.time()
    result = function_ejercicio1(n)
    end_time = time.time()
    return end_time - start_time, result

def ejecutar_ejercicio1():
    """
    Ejecuta el ejercicio 1 con diferentes tamaños de input
    """
    print("=== EJERCICIO 1 ===")
    print("Análisis de complejidad: O(n² * log(n))")
    print()
    
    # Tamaños de input a probar
    sizes = [1, 10, 100, 1000, 10000, 100000, 1000000]
    tiempos = []
    resultados = []
    
    print("Tamaño (n)\tTiempo (s)\tResultado")
    print("-" * 40)
    
    for n in sizes:
        tiempo, resultado = medir_tiempo_ejercicio1(n)
        tiempos.append(tiempo)
        resultados.append(resultado)
        print(f"{n:>8}\t{tiempo:.6f}\t{resultado:>10}")
    
    # Crear gráfica
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, tiempos, 'bo-', linewidth=2, markersize=8)
    plt.xlabel('Tamaño de Input (n)')
    plt.ylabel('Tiempo de Ejecución (segundos)')
    plt.title('Ejercicio 1: Tiempo vs Tamaño de Input\nComplejidad: O(n² * log(n))')
    plt.xscale('log')
    plt.yscale('log')
    plt.grid(True, alpha=0.3)
    
    # Añadir anotaciones para algunos puntos
    for i, (size, tiempo) in enumerate(zip(sizes, tiempos)):
        if i % 2 == 0:  # Anotar cada dos puntos para evitar saturación
            plt.annotate(f'({size}, {tiempo:.2e})', 
                        (size, tiempo), 
                        textcoords="offset points", 
                        xytext=(0,10), 
                        ha='center')
    
    plt.tight_layout()
    plt.savefig('ejercicio1_grafica.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return sizes, tiempos, resultados

if __name__ == "__main__":
    ejecutar_ejercicio1()
