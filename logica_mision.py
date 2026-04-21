def calcular_combustible(distancia, consumo):
    resultado = distancia * consumo
    return resultado

def configurar_nave(nombre, modelo, estado):
    nave = {
        "nombre": nombre,
        "modelo": modelo,
        "estado": estado
    }
    print(f"la nave fue configurada con éxito.")
    print(f"nombre: {nave['nombre']}, modelo: {nave['modelo']}, estado: {nave['estado']}")

def obtener_coordenadas():
    coordenadas = (10.5, 20.3, 5.0)
    return coordenadas
def registrar_tripulantes(cantidad_tripulantes):
    tripulantes = []
    for numero_tripulante in range(cantidad_tripulantes):
        tripulante = input(f"seleccione el tripulante {numero_tripulante + 1}: ")
        tripulantes.append(tripulante)
    return tripulantes
