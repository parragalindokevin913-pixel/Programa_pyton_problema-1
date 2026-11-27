# =====================================================
# FASE 5 - EVALUACIÓN FINAL PO
# Problema 1: Nivel de compromiso de clientes
# =====================================================

# Función de clasificación
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Programa principal
matriz_sesiones = [
    ["CLI-001", 240, 12],
    ["CLI-002", 45, 2],
    ["CLI-003", 150, 6],
    ["CLI-004", 200, 5],
    ["CLI-005", 90, 10],
    ["CLI-006", 300, 9]
]

# Mostrar informe
print("=" * 50)
print("   INFORME DE COMPROMISO POR CLIENTE")
print("=" * 50)
print(f"{'ID Cliente':<15} | {'Clasificación':<15}")
print("-" * 50)

# Recorrer la matriz
for sesion in matriz_sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    nivel = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<15} | {nivel:<15}")

print("=" * 50)
print(f"Total de sesiones evaluadas: {len(matriz_sesiones)}")
print("=" * 50)
