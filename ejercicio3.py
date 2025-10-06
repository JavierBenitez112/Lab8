"""
Ejercicio No. 3 - Análisis de Complejidad y Profiling

Programa original en C:
void function (int n) {
    int i, j;
    for (i=1; i<=n/3; i++) {
        for (j=1; j<=n; j+=4) {
            printf("Sequence\n");
        }
    }
}

a) Análisis de complejidad:
- Primer bucle: i va de 1 a n/3, entonces ejecuta n/3 veces
- Segundo bucle: j va de 1 a n incrementando de 4 en 4, entonces ejecuta n/4 veces
- Por lo tanto, la complejidad es O((n/3) * (n/4)) = O(n²/12) = O(n²)

Complejidad total: O(n²)
"""

import time
import matplotlib.pyplot as plt
import numpy as np

def function_ejercicio3(n):
    """
    Implementación del programa del ejercicio 3
    """
    counter = 0
    
    # Primer bucle: i va de 1 a n/3
    for i in range(1, n//3 + 1):
        # Segundo bucle: j va de 1 a n incrementando de 4 en 4
        j = 1
        while j <= n:
            # printf("Sequence\n") - simulamos con un contador
            counter += 1
            j += 4
    
    return counter

def medir_tiempo_ejercicio3(n):
    """
    Mide el tiempo de ejecución para un valor de n dado
    """
    start_time = time.time()
    result = function_ejercicio3(n)
    end_time = time.time()
    return end_time - start_time, result

def ejecutar_ejercicio3():
    """
    Ejecuta el ejercicio 3 con diferentes tamaños de input
    """
    print("=== EJERCICIO 3 ===")
    print("Análisis de complejidad: O(n²)")
    print()
    
    # Tamaños de input a probar
    sizes = [1, 10, 100, 1000, 10000, 100000, 1000000]
    tiempos = []
    resultados = []
    
    print("Tamaño (n)\tTiempo (s)\tResultado")
    print("-" * 40)
    
    for n in sizes:
        tiempo, resultado = medir_tiempo_ejercicio3(n)
        tiempos.append(tiempo)
        resultados.append(resultado)
        print(f"{n:>8}\t{tiempo:.6f}\t{resultado:>10}")
    
    # Crear gráfica
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, tiempos, 'go-', linewidth=2, markersize=8)
    plt.xlabel('Tamaño de Input (n)')
    plt.ylabel('Tiempo de Ejecución (segundos)')
    plt.title('Ejercicio 3: Tiempo vs Tamaño de Input\nComplejidad: O(n²)')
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
    plt.savefig('ejercicio3_grafica.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return sizes, tiempos, resultados

if __name__ == "__main__":
    ejecutar_ejercicio3()
