"""
Ejercicio No. 5 - Análisis de Enunciados Verdaderos/Falsos

Decidir si los siguientes enunciados son verdaderos o falsos y justificar:

a) Si f(n) = Θ(g(n)) y g(n) = Θ(h(n)), entonces h(n) = Θ(f(n)).
b) Si f(n) = O(g(n)) y g(n) = O(h(n)), entonces h(n) = Ω(f(n)).
c) f(n) = Θ(n!), donde f(n) está definido por ser el tiempo de ejecución del programa A(n).
"""

def analizar_enunciado_a():
    """
    Análisis del enunciado a)
    """
    print("a) Si f(n) = Θ(g(n)) y g(n) = Θ(h(n)), entonces h(n) = Θ(f(n)).")
    print()
    print("ANÁLISIS:")
    print("Si f(n) = Θ(g(n)), entonces existen constantes c₁, c₂, n₀ tales que:")
    print("c₁ * g(n) ≤ f(n) ≤ c₂ * g(n) para todo n ≥ n₀")
    print()
    print("Si g(n) = Θ(h(n)), entonces existen constantes c₃, c₄, n₁ tales que:")
    print("c₃ * h(n) ≤ g(n) ≤ c₄ * h(n) para todo n ≥ n₁")
    print()
    print("Combinando ambas desigualdades:")
    print("c₁ * c₃ * h(n) ≤ f(n) ≤ c₂ * c₄ * h(n)")
    print()
    print("Por lo tanto, h(n) = Θ(f(n)) con constantes c₁*c₃ y c₂*c₄")
    print()
    print("RESPUESTA: VERDADERO")
    print("JUSTIFICACIÓN: La relación Θ es transitiva y simétrica.")
    print()

def analizar_enunciado_b():
    """
    Análisis del enunciado b)
    """
    print("b) Si f(n) = O(g(n)) y g(n) = O(h(n)), entonces h(n) = Ω(f(n)).")
    print()
    print("ANÁLISIS:")
    print("Si f(n) = O(g(n)), entonces existe una constante c₁ tal que:")
    print("f(n) ≤ c₁ * g(n) para n suficientemente grande")
    print()
    print("Si g(n) = O(h(n)), entonces existe una constante c₂ tal que:")
    print("g(n) ≤ c₂ * h(n) para n suficientemente grande")
    print()
    print("Combinando:")
    print("f(n) ≤ c₁ * g(n) ≤ c₁ * c₂ * h(n)")
    print("Por lo tanto: f(n) ≤ c₁ * c₂ * h(n)")
    print()
    print("Esto significa que h(n) ≥ (1/(c₁ * c₂)) * f(n)")
    print("Por definición de Ω: h(n) = Ω(f(n))")
    print()
    print("RESPUESTA: VERDADERO")
    print("JUSTIFICACIÓN: La relación O es transitiva, y si f = O(h), entonces h = Ω(f).")
    print()

def analizar_enunciado_c():
    """
    Análisis del enunciado c)
    """
    print("c) f(n) = Θ(n!), donde f(n) está definido por ser el tiempo de ejecución del programa A(n):")
    print()
    print("def A(n):")
    print("    atupla = tuple(range(0, n))  # O(n)")
    print("    S = set()")
    print("    for i in range(0, n):  # n iteraciones")
    print("        for j in range (i + 1, n):  # n-i-1 iteraciones")
    print("            S.add(atupla[i:j])  # O(j-i) para crear la tupla")
    print()
    print("ANÁLISIS DETALLADO:")
    print("1. atupla = tuple(range(0, n)): O(n)")
    print("2. S = set(): O(1)")
    print("3. Bucle externo: i va de 0 a n-1, entonces n iteraciones")
    print("4. Bucle interno: j va de i+1 a n-1")
    print("   - Para i=0: j va de 1 a n-1 → n-1 iteraciones")
    print("   - Para i=1: j va de 2 a n-1 → n-2 iteraciones")
    print("   - ...")
    print("   - Para i=n-2: j va de n-1 a n-1 → 1 iteración")
    print()
    print("Total de iteraciones del bucle interno:")
    print("(n-1) + (n-2) + ... + 1 = n(n-1)/2 = O(n²)")
    print()
    print("5. S.add(atupla[i:j]):")
    print("   - atupla[i:j] crea una tupla de tamaño j-i")
    print("   - En el peor caso, j-i puede ser hasta n-1")
    print("   - Crear la tupla: O(j-i)")
    print("   - Añadir al set: O(1) en promedio")
    print()
    print("ANÁLISIS DE COMPLEJIDAD:")
    print("Para cada par (i,j) donde i < j:")
    print("- Crear atupla[i:j]: O(j-i)")
    print("- Total: Σ(i=0 to n-1) Σ(j=i+1 to n-1) O(j-i)")
    print()
    print("Simplificando:")
    print("Σ(i=0 to n-1) Σ(j=i+1 to n-1) (j-i)")
    print("= Σ(i=0 to n-1) Σ(k=1 to n-i-1) k")
    print("= Σ(i=0 to n-1) (n-i-1)(n-i)/2")
    print()
    print("Esta suma es aproximadamente n³/6, por lo tanto O(n³)")
    print()
    print("RESPUESTA: FALSO")
    print("JUSTIFICACIÓN: La complejidad real es O(n³), no Θ(n!).")
    print("El programa tiene complejidad cúbica debido a los bucles anidados")
    print("y la creación de sub-tuplas, no factorial.")
    print()

def ejecutar_ejercicio5():
    """
    Ejecuta el análisis del ejercicio 5
    """
    print("=== EJERCICIO 5 ===")
    print("Análisis de Enunciados Verdaderos/Falsos")
    print("=" * 50)
    print()
    
    analizar_enunciado_a()
    print("=" * 50)
    print()
    
    analizar_enunciado_b()
    print("=" * 50)
    print()
    
    analizar_enunciado_c()
    print("=" * 50)
    print()
    
    print("RESUMEN DE RESPUESTAS:")
    print("a) VERDADERO - La relación Θ es transitiva y simétrica")
    print("b) VERDADERO - Si f = O(h), entonces h = Ω(f)")
    print("c) FALSO - La complejidad real es O(n³), no Θ(n!)")

if __name__ == "__main__":
    ejecutar_ejercicio5()
