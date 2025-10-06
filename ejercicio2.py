"""
Ejercicio No. 2 - Análisis de Complejidad y Profiling

Programa original en C:
void function (int n) {
    if (n <= 1) return;
    int i, j;
    for (i = 1; i <= n; i++) {
        for (j = 1; j <= n; j++) {
            printf ("Sequence\n");
            break;
        }
    }
}

a) Análisis de complejidad:
- El bucle externo ejecuta n veces (i de 1 a n)
- El bucle interno ejecuta 1 vez por cada iteración del externo debido al break
- Por lo tanto, la complejidad es O(n)

Complejidad total: O(n)
"""

import time
import matplotlib.pyplot as plt
import numpy as np

def function_ejercicio2(n):
    """
    Implementación del programa del ejercicio 2
    """
    if n <= 1:
        return 0
    
    counter = 0
    
    # Bucle externo: i va de 1 a n
    for i in range(1, n + 1):
        # Bucle interno: j va de 1 a n, pero se rompe en la primera iteración
        for j in range(1, n + 1):
            # printf("Sequence\n") - simulamos con un contador
            counter += 1
            break  # Se rompe en la primera iteración
    
    return counter

def medir_tiempo_ejercicio2(n):
    """
    Mide el tiempo de ejecución para un valor de n dado
    """
    start_time = time.time()
    result = function_ejercicio2(n)
    end_time = time.time()
    return end_time - start_time, result

def ejecutar_ejercicio2():
    """
    Ejecuta el ejercicio 2 con diferentes tamaños de input
    """
    print("=== EJERCICIO 2 ===")
    print("Análisis de complejidad: O(n)")
    print()
    
    # Tamaños de input a probar
    sizes = [1, 10, 100, 1000, 10000, 100000, 1000000]
    tiempos = []
    resultados = []
    
    print("Tamaño (n)\tTiempo (s)\tResultado")
    print("-" * 40)
    
    for n in sizes:
        tiempo, resultado = medir_tiempo_ejercicio2(n)
        tiempos.append(tiempo)
        resultados.append(resultado)
        print(f"{n:>8}\t{tiempo:.6f}\t{resultado:>10}")
    
    # Crear gráfica
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, tiempos, 'ro-', linewidth=2, markersize=8)
    plt.xlabel('Tamaño de Input (n)')
    plt.ylabel('Tiempo de Ejecución (segundos)')
    plt.title('Ejercicio 2: Tiempo vs Tamaño de Input\nComplejidad: O(n)')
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
    plt.savefig('ejercicio2_grafica.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return sizes, tiempos, resultados

if __name__ == "__main__":
    ejecutar_ejercicio2()
