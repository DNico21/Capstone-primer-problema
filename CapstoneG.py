from itertools import permutations

def agrupar_por_fortalezas(personas):
    """
    Agrupa personas en equipos balanceados donde cada miembro destaca en una categoría diferente.
    
    personas: lista de diccionarios con estructura:
    [{"nombre": "Juan", "a": 85, "b": 70, "c": 60, "d": 75}, ...]
    """
    categorias = ['a', 'b', 'c', 'd']
    grupos = []
    personas_usadas = set()
    
    # Intentar formar grupos de 4 personas
    for combo in permutations(range(len(personas)), 4):
        if any(i in personas_usadas for i in combo):
            continue
        
        grupo = [personas[i] for i in combo]
        
        # Verificar que cada persona destaca en una categoría diferente
        categorias_asignadas = []
        valido = True
        
        for persona in grupo:
            mejor_cat = max(categorias, key=lambda x: persona[x])
            if mejor_cat in categorias_asignadas:
                valido = False
                break
            categorias_asignadas.append(mejor_cat)
        
        if valido and len(categorias_asignadas) == 4:
            grupos.append(grupo)
            personas_usadas.update(combo)
            if len(grupos) * 4 == len(personas):
                break
    
    # Mostrar resultados
    for i, grupo in enumerate(grupos, 1):
        print(f"\n=== GRUPO {i} ===")
        for persona in grupo:
            mejor = max(['a', 'b', 'c', 'd'], key=lambda x: persona[x])
            print(f"{persona['nombre']}: Destaca en {mejor.upper()} ({persona[mejor]} pts)")

# Ejemplo de uso
personas = [
    {"nombre": "Juan", "a": 90, "b": 60, "c": 70, "d": 65},
    {"nombre": "María", "a": 75, "b": 85, "c": 70, "d": 60},
    {"nombre": "Carlos", "a": 70, "b": 70, "c": 88, "d": 65},
    {"nombre": "Ana", "a": 65, "b": 70, "c": 75, "d": 92},
]

agrupar_por_fortalezas(personas)
