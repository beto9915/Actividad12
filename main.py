def quick_sort(lista):
    if len(lista)<=1:
        return lista
    pivote=lista[0]
    menor=[x for x in lista[1:] if x<pivote]
    igual=[x for x in lista if x==pivote]
    mayor=[x for x in lista[1:] if x>pivote]
    return quick_sort(mayor)+igual+quick_sort(menor)
def busqueda_secuencial(lista, objetivo):
    for i in range(len(lista)):
        if lista[i]==objetivo:
            return i
    return -1
cantidad=int(input("Cuantos repartidores participaron?: "))
repartidores={}
for i in range(cantidad):
    nombre=input("Ingrese el nombre:")
    cantidad_paquetes=int(input("Ingrese la cantidad de paquetes entregados: "))
    zona=input("Ingrese la zona asignada: ")
    repartidores[nombre]={"cantidad": cantidad_paquetes, "zona": zona}
orden_por_cantidad=[repartidores[n]["cantidad"] for n in repartidores]
ordenados=quick_sort(orden_por_cantidad)
print("==============RANKIN REPARTIDORES===============")
