from Modulos.cliente import Registroclientes
from Modulos.mascota import Mascota
from Modulos.producto import Productos
from Modulos.veterinario import Veterinarios
from Modulos.turno import Turnos
from Modulos.ventas import Ventas

clientes = []
veterinarios=[]
productos=[]
mascotas=[]
turnos=[]
ventas=[]

#CRUD CLIENTE
def registrar_cliente():
    print("Registrar Cliente")
    nombre=input("Ingrese su Nombre: ")
    telefono=input("Ingrese su Telefono: ")
    direccion=input("Ingrese su Direccion: ")
    cliente=Registroclientes(nombre,telefono,direccion)
    clientes.append(cliente)
    print("El cliente ha sido registrado")

def ver_cliente():
    print ("Lista de Clientes")
    if not clientes :
        print("No hay clientes registrados")
        return
    for i, c in enumerate(clientes):
        print(f"{i+1}. {c}")

def eliminar_cliente():
    ver_cliente()
    if not clientes :
        return
    try:
     delete_cliente=int(input("Elija el Cliente que desea Eliminar: ")) -1
     clientes.pop(delete_cliente)
     print("Cliente Eliminado")
    except :
        print("Caracter Invalido")


def actualizar_cliente() :
    ver_cliente()
    if not clientes :
        return
    try :
      update_cliente=int(input("Elija el Cliente que desea Actualizar: ")) -1
      cliente_seleccionado=clientes [update_cliente]
    except :
        print("Caracter Invalido")
        return
    print("¿Que desea modificar?")
    print("1.Nombre")
    print ("2.Telefono")
    print ("3.Direccion")
    opcion=input("Elija una de las opciones: ")
    if opcion == "1":
        nuevo_name=input("Escriba el nuevo nombre: ")
        cliente_seleccionado.set_nombre(nuevo_name)
    elif opcion == "2" :
        nuevo_tel=input("Escriba el nuevo telefono: ")
        cliente_seleccionado.set_telefono(nuevo_tel)
    elif opcion == "3" :
        nuevo_direc=input("Escriba la nueva direccion: ")
        cliente_seleccionado.set_direccion(nuevo_direc)
    else :
        print("Opcion Invalida")
    print ("Actualizacion Concretada")

#CRUD MASCOTA
def registrar_mascota () :
    print("Registro de Mascota")
    nombre_mascota=input("Ingrese el nombre de la mascota: ")
    especie_mascota=input("Ingrese la especie: ")
    raza_mascota=input("Ingrese la raza: ")
    try :
     edad_mascota=int(input("Ingrese la edad: "))
     mascota_total=Mascota (nombre_mascota,especie_mascota,edad_mascota,raza_mascota)
    except ValueError as e:
        print(f"Error:{e}")
        return
    mascotas.append(mascota_total)
    print("Mascota Registrada")

def ver_mascota():
    print ("Lista de Mascotas: ")
    if not mascotas :
        print("No hay mascotas registradas")
        return
    for i, m in enumerate(mascotas):
        print(f"{i+1}. {m}")



def eliminar_mascota():
    ver_mascota()
    if not mascotas :
        return
    try:
     delete_mascota=int(input("Elija la Mascota que desea Eliminar: ")) -1
     mascotas.pop(delete_mascota)
     print("Mascota Eliminada")
    except :
        print("Caracter Invalido")

def actualizar_mascota() :
    ver_mascota()
    if not mascotas :
        return
    try :
      update_mascota=int(input("Elija la Mascota que desea Actualizar: ")) -1
      mascota_seleccionada=mascotas [update_mascota]
    except :
        print("Caracter Invalido")
        return
    print("¿Que desea modificar?")
    print("1.Edad")
    opcion1=input("Elija una de las opciones: ")
    if opcion1 == "1" or opcion1 == "edad" or opcion1 == "Edad":
        nueva_edad_m=input("Escriba la nueva edad: ")
        mascota_seleccionada.set_edad(nueva_edad_m)
    else :
        print("Opcion Invalida")
    print ("Actualizacion Concretada")

    #CRUD PRODUCTOS 
def registrar_producto():
    print("Registrar Producto")
    nombre_producto=input("Ingrese el nombre del producto: ")
    categoria=input("Ingrese categoria del producto: ")
    try:
     precio=float(input("Ingrese el precio del producto: "))
     producto=Productos(nombre_producto,precio,categoria)
    except ValueError as p :
        print(f"Error:{p}")
        return
    productos.append(producto)
    print("El producto ha sido registrado")

def ver_producto():
    print ("Lista de Productos: ")
    if not productos :
        print("No hay productos registrados")
        return
    for i, n in enumerate(productos):
        print(f"{i+1}. {n}")

def eliminar_producto():
    ver_producto()
    if not productos :
        return
    try:
     delete_producto=int(input("Elija el Producto que desea Eliminar: ")) -1
     productos.pop(delete_producto)
     print("Producto Eliminado")
    except :
        print("Caracter Invalido")

def actualizar_producto() :
    ver_producto()
    if not productos :
        return
    try :
      update_producto=int(input("Elija el Producto que desea Actualizar: ")) -1
      producto_seleccionado=productos [update_producto]
    except :
        print("Caracter Invalido")
        return
    print("¿Que desea modificar?")
    print("1.Precio")
    opcion_p=input("Elija una de las opciones: ")
    if opcion_p == "1"or opcion_p == "precio" or opcion_p == "Precio":
        nuevo_precio_p=input("Escriba el nuevo precio: ")
        producto_seleccionado.set_precio(nuevo_precio_p)
    
#CRUD VETERINARIOS
def registrar_veterinario():
    print("Registrar Veterinario")
    nombre_vet=input("Ingrese su Nombre del Veterinario: ")
    especialidad_vet=input("Ingrese su Especialidad: ")
    veterinario=Veterinarios(nombre_vet,especialidad_vet)
    veterinarios.append(veterinario)
    print("El veterinario ha sido registrado")

def ver_veterinario():
    print ("Lista de Veterinarios: ")
    if not veterinarios :
        print("No hay veterinarios registrados")
        return
    for i, v in enumerate(veterinarios):
        print(f"{i+1}. {v}")

def eliminar_veterinario():
    ver_veterinario()
    if not veterinarios :
        return
    try:
     delete_veterinario=int(input("Elija el Veterinario que desea Eliminar: ")) -1
     veterinarios.pop(delete_veterinario)
     print("Veterinario Eliminado")
    except :
        print("Caracter Invalido")

def actualizar_veterinario() :
    ver_veterinario()
    if not veterinarios :
        return
    try :
      update_veterinario=int(input("Elija el Veterinario que desea Actualizar: ")) -1
      veterinario_seleccionado=veterinarios [update_veterinario]
    except :
        print("Caracter Invalido")
        return
    print("¿Que desea modificar?")
    print("1.Nombre")
    print("2.Especialidad")
    print("3.Estado")
    opcion_v=input("Elija una de las opciones: ")
    if opcion_v == "1":
        nuevo_name_vet=input("Escriba el nuevo nombre: ")
        veterinario_seleccionado.set_nombre(nuevo_name_vet)
    elif opcion_v == "2" :
        nueva_espec=input("Escriba la nueva especialidad: ")
        veterinario_seleccionado.set_especialidad(nueva_espec)
    elif opcion_v == "3" :
        nuevo_estado=input("Estado (true/false): ")
        veterinario_seleccionado.set_disponible(nuevo_estado.lower()=="true")
    else :
        print("Opcion Invalida")
    print ("Actualizacion Concretada")

#TURNOS CRUD
def registrar_turno():
    print("Registrar Turno")
    ver_cliente()
    if not clientes :
        return
    try:
      index_clientes=int(input("Ingrese el Cliente que desea registrar el turno: ")) -1
      cliente_elegido=clientes[index_clientes]
    except :
        print("Cliente Invalido")
        return
    ver_mascota()
    if not mascotas :
        return
    try:
      index_mascotas=int(input("Ingrese la mascota del cliente que desea registrar en el turno: ")) -1
      mascota_elegida=mascotas[index_mascotas]
    except :
        print("Mascota Invalida")
        return
    ver_veterinario()
    if not veterinarios :
        return
    try:
      index_veterinarios=int(input("Ingrese el Veterinario que desea registrar al turno: ")) -1
      veterinario_elegido=veterinarios[index_veterinarios]
    except :
        print("Veterinario Invalido")
        return
    
    if not veterinario_elegido.esta_disponible():
        print("Este Veterinario no esta disponible , por favor elija a otro")
        return
    fecha_turno=input("Ingrese dd/mm/aa del turno: ")
    hora_turno=input("Ingrese hh:mm del turno: ")
    turno_creado=Turnos(cliente_elegido,mascota_elegida,veterinario_elegido,fecha_turno,hora_turno)
    turnos.append(turno_creado)
    print("Turno creado Exitosamente")

def ver_turno ():
    print ("Lista de Turnos: ")
    if not turnos :
        print("No hay turnos registrados")
        return
    for i, t in enumerate(turnos):
        print(f"{i+1}. {t}")

def eliminar_turno():
    ver_turno()
    if not turnos :
        return
    try:
     delete_turno=int(input("Elija el Turno que desea Eliminar: ")) -1
     turnos.pop(delete_turno)
     print("Turno Eliminado")
    except :
        print("Caracter Invalido")

def listado_mascota ():
    ver_mascota ()
    if not mascotas:
        return
    try:
        index_mascotas_listado=int(input("Seleccione mascota: ")) -1
        mascota_elegida_listado=mascotas[index_mascotas_listado]
    except:
        print("Numero Invalido")
        return
    print(f"Turnos de la Mascota: {mascota_elegida_listado.obtener_nombre()}")
    encontrado=False
    for g in turnos:
        if g.obtener_mascota_t() == mascota_elegida_listado:
            print(g)
            encontrado=True
    if not encontrado :
        print("Esta mascota no tiene Turnos")

def listado_veterinarios ():
    ver_veterinario ()
    if not veterinarios:
        return
    try:
        index_veterinario_listado=int(input("Seleccione Veterinario: ")) -1
        veterinario_elegido_listado=veterinarios[index_veterinario_listado]
    except:
        print("Numero Invalido")
        return
    print(f"Turnos de el Veterinario: {veterinario_elegido_listado.obtener_nombre()}")
    encontrado=False
    for f in turnos:
        if f.obtener_veterinario_t() == veterinario_elegido_listado:
            print(f)
            encontrado=True
    if not encontrado :
        print("Este Veterinario no tiene Turnos")
    
    #CRUD VENTAS

def registrar_venta () :
    print("Registre una Venta")
    ver_cliente()
    if not clientes :
        print("No hay clientes registrados")
        return
    try:
        index_cliente_v=int(input("Elija el cliente: ")) -1
        cliente_venta_seleccionado=clientes[index_cliente_v]
    except: 
        print("Numero Invalido")
        return
    ver_producto()
    if not productos :
        print("No hay productos registrados")
        return
    try:
        index_producto_v=int(input("Elija el producto: ")) -1
        producto_venta_seleccionado=productos[index_producto_v]
    except:
        print("Numero Invalido")
        return
    try:
        cantidad_venta_c=int(input("Cantidad Comprada: ")) 
        if cantidad_venta_c <=0 :
            print("Cantidad Invalida")
            return
    except:
        print("La cantidad debe ser entera")
        return
    
    venta_creada=Ventas(cliente_venta_seleccionado,producto_venta_seleccionado,cantidad_venta_c)
    ventas.append(venta_creada)
    print("Venta registrada Exitosamente")
    print(f"Total de la venta: ${venta_creada.obtener_total_v()}")

def ver_venta ():
    print ("Lista de Ventas: ")
    if not ventas :
        print("No hay ventas registradas")
        return
    for i, j in enumerate(ventas):
        print(f"{i+1}. {j}")

def ventas_por_cliente ():
    print("Totales de los Clientes")
    if not ventas :
        print("No se encontraron ventas")
        return
    totales={}
    for ñ in ventas:
        nom=ñ.obtener_cliente_v().obtener_nombre()
        if nom not in totales:
            totales[nom]= 0
        totales[nom] += float(ñ.obtener_total_v())
    for k , total in totales.items():
        print(f"{k}: ${total}")
