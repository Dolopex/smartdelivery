#Una empresa llamada SmartDelivery, ésta empresa necesita una plataforma que gestione envios, que optimice rutas,
#asigne repartidores, haga el cálculo de las tarifas
#NECESITAMOS: registro de pedidos, motor de rutas, asignación de repartidores y el calculo de las tarifas
#USAR: parámetros por omision y directorios, Desempaquetado y parametros por omision, directorios

repartidores = ["Luis","Roy","Donacel","Bleyder"]

rutas ={
    'Marbella': {'Tarifa': 10000, 'Repartidores': [repartidores[1], repartidores[3]], 'Km':10},
    'Torices': {'Tarifa': 25000, 'Repartidores': [repartidores[1], repartidores[3]],'Km':15},
    'Bicentenario': {'Tarifa': 75000, 'Repartidores': [repartidores[2], repartidores[3]],'Km':30},
    'Centro': {'Tarifa': 0, 'Repartidores': [repartidores[0], repartidores[3], repartidores[2]], 'Km':0}
}

def calcular_tarifa(zona):
    tarifa = rutas[zona]['Tarifa']
    return tarifa


def asignar_repartidor(zona, *asignado):
    disponibles = rutas[zona]['Repartidores']
    
    for repartidor in asignado:
        if repartidor in disponibles:
            return f"Repartidor asignado: {repartidor}"
    
    return f"Repartidores disponibles en {zona}: {', '.join(disponibles)}"

def registrar_envio(cliente, zona):
    tarifa = calcular_tarifa(zona)
    
    envio = {
        "cliente": cliente,
        "zona": zona,
        "tarifa": tarifa,
        "Km": rutas[zona]["Km"],
    }
    
    return envio


pedido = registrar_envio(
    "Carlos Pérez",
    zona="Bicentenario",
)

print(
    f"Cliente: {pedido['cliente']}\n"
    f"Zona: {pedido['zona']}\n"
    f"Tarifa: ${pedido['tarifa']}\n"
    f"Km: {pedido['Km']}"
)
