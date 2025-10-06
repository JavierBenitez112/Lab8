"""
Ejercicio No. 4 - Análisis de Casos de Búsqueda Lineal

Análisis de los casos de Búsqueda Lineal (Linear Search):

Mejor caso:
- El elemento buscado está en la primera posición del arreglo
- Solo se necesita 1 comparación
- Complejidad: O(1)

Caso promedio:
- El elemento buscado está en el medio del arreglo (en promedio)
- Se necesitan aproximadamente n/2 comparaciones
- Complejidad: O(n)

Peor caso:
- El elemento buscado está en la última posición del arreglo o no existe
- Se necesitan n comparaciones
- Complejidad: O(n)

Procedimiento detallado:
1. Mejor caso: O(1) - elemento encontrado inmediatamente
2. Caso promedio: O(n) - elemento encontrado después de n/2 comparaciones en promedio
3. Peor caso: O(n) - elemento no encontrado o encontrado al final
"""

def busqueda_lineal(arr, elemento):
    """
    Implementación de búsqueda lineal
    Retorna el índice del elemento si se encuentra, -1 si no
    """
    for i in range(len(arr)):
        if arr[i] == elemento:
            return i
    return -1

def analizar_casos_busqueda_lineal():
    """
    Analiza los diferentes casos de búsqueda lineal
    """
    print("=== EJERCICIO 4 ===")
    print("Análisis de Casos de Búsqueda Lineal")
    print()
    
    # Ejemplo con arreglo de prueba
    arr = [3, 7, 1, 9, 4, 6, 2, 8, 5]
    n = len(arr)
    
    print(f"Arreglo de prueba: {arr}")
    print(f"Tamaño del arreglo: {n}")
    print()
    
    # Mejor caso: buscar el primer elemento
    elemento_mejor = arr[0]
    indice_mejor = busqueda_lineal(arr, elemento_mejor)
    print(f"MEJOR CASO:")
    print(f"  - Buscar elemento: {elemento_mejor} (primer elemento)")
    print(f"  - Comparaciones necesarias: 1")
    print(f"  - Índice encontrado: {indice_mejor}")
    print(f"  - Complejidad: O(1)")
    print()
    
    # Caso promedio: buscar un elemento en el medio
    elemento_promedio = arr[n//2]
    indice_promedio = busqueda_lineal(arr, elemento_promedio)
    print(f"CASO PROMEDIO:")
    print(f"  - Buscar elemento: {elemento_promedio} (elemento del medio)")
    print(f"  - Comparaciones necesarias: {n//2 + 1}")
    print(f"  - Índice encontrado: {indice_promedio}")
    print(f"  - Complejidad: O(n)")
    print()
    
    # Peor caso: buscar el último elemento
    elemento_peor = arr[-1]
    indice_peor = busqueda_lineal(arr, elemento_peor)
    print(f"PEOR CASO:")
    print(f"  - Buscar elemento: {elemento_peor} (último elemento)")
    print(f"  - Comparaciones necesarias: {n}")
    print(f"  - Índice encontrado: {indice_peor}")
    print(f"  - Complejidad: O(n)")
    print()
    
    # Caso de elemento no encontrado
    elemento_no_existe = 99
    indice_no_existe = busqueda_lineal(arr, elemento_no_existe)
    print(f"ELEMENTO NO ENCONTRADO:")
    print(f"  - Buscar elemento: {elemento_no_existe} (no existe en el arreglo)")
    print(f"  - Comparaciones necesarias: {n}")
    print(f"  - Índice encontrado: {indice_no_existe}")
    print(f"  - Complejidad: O(n)")
    print()
    
    print("RESUMEN:")
    print("  - Mejor caso: O(1) - elemento en primera posición")
    print("  - Caso promedio: O(n) - elemento en posición media")
    print("  - Peor caso: O(n) - elemento en última posición o no existe")
    print()
    
    print("PROCEDIMIENTO DETALLADO:")
    print("1. Mejor caso: El elemento buscado está en la primera posición.")
    print("   Solo se requiere 1 comparación, por lo tanto O(1).")
    print()
    print("2. Caso promedio: El elemento buscado está en una posición aleatoria.")
    print("   En promedio, se encuentra después de n/2 comparaciones.")
    print("   Por lo tanto, la complejidad es O(n).")
    print()
    print("3. Peor caso: El elemento buscado está en la última posición o no existe.")
    print("   Se requieren n comparaciones para determinar que no está presente.")
    print("   Por lo tanto, la complejidad es O(n).")

def ejecutar_ejercicio4():
    """
    Ejecuta el análisis del ejercicio 4
    """
    analizar_casos_busqueda_lineal()

if __name__ == "__main__":
    ejecutar_ejercicio4()
