#funcion que defina el total con el iva de acuerdo al precio y cantidad

def total_con_iva(precio, cantidad, iva=1.19):
    total = precio * cantidad * iva
    return total


print("El precio total es:",(total_con_iva(15000, 3)),"COP" )

#promedio de ventas a la semana

def promedio (ventas, semanas):
    prom = sum(ventas) / semanas
    return prom

ventas_semana = [23,12,21,13,15,17]
    
print("El promedio de ventas es:",(promedio(ventas_semana,2)))