from logica_mision import calcular_combustible, configurar_nave, obtener_coordenadas, registrar_tripulantes

if __name__ == "__main__":
    # Calcular combustible
    distancia = 20
    coonsumo = 0.5
    combustible_necesario = calcular_combustible(distancia, coonsumo)
    print(f"Combustible necesario para la misión: {combustible_necesario} litros")

    # Configurar nave
    configurar_nave("Explorer", "X-200", "Listo para el lanzamiento")

    # Obtener coordenadas
    coordenadas = obtener_coordenadas()
    print(f"Coordenadas de la misión: {coordenadas}")

    # Registrar tripulantes
    cantidad_tripulantes = int(input("Seleccione la cantidad de tripulantes para la misión: "))
    tripulantes = registrar_tripulantes(cantidad_tripulantes)
    print(f"Tripulantes registrados: {tripulantes}")