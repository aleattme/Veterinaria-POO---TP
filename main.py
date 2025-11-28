import sistemas

#MENU PRINCIPAL
def menu_principal():
    while True :
        print("\n"+"-"*50)
        print("\n           Sistema de Veterinaria")
        print("\n"+"-"*50)
        print("1.Gestion de Clientes")
        print("2.Gestion de Mascotas")
        print("3.Gestion de Productos")
        print("4.Gestion de Veterinarios")
        print("5.Gestion de Turnos")
        print("6.Gestion de Ventas")
        print("7.Salir")
        opcion_tomada_menu=input("Elija una opcion: ")
        if opcion_tomada_menu == "1":
            menu_cliente()
        elif opcion_tomada_menu == "2":
            menu_mascota()
        elif opcion_tomada_menu == "3":
            menu_producto()
        elif opcion_tomada_menu == "4":
            menu_veterinario ()
        elif opcion_tomada_menu== "5":
            menu_turno ()
        elif opcion_tomada_menu == "6":
            menu_ventas()
        elif opcion_tomada_menu == "7":  
            print("Salida Exitosa")
            break
        else:
            print("Opcion Invalida")

#MENU CLIENTE
def menu_cliente():
    while True:
        print("\n"+"-"*50)
        print("\n           Bienvenido al Menu de Clientes")
        print("\n"+"-"*50)
        print("1.Registrar Cliente")
        print("2.Mostrar listado de Clientes")
        print("3.Actualizar Clientes")
        print("4.Eliminar Clientes")
        print("5.Volver")
        opcion_tomada_mcliente=input("Elija una opcion: ")
        if opcion_tomada_mcliente == "1":
            sistemas.registrar_cliente()
        elif opcion_tomada_mcliente == "2":
            sistemas.ver_cliente()
        elif opcion_tomada_mcliente == "3":
            sistemas.actualizar_cliente()
        elif opcion_tomada_mcliente == "4":
            sistemas.eliminar_cliente()
        elif opcion_tomada_mcliente == "5":
            break
        else:
            print("Opcion Invalida")

#MENU MASCOTA
def menu_mascota():
    while True :
        print("\n"+"-"*50)
        print("\n           Bienvenido al Menu de Mascotas")
        print("\n"+"-"*50)
        print("1.Registrar Mascota")
        print("2.Mostrar listado de Mascotas")
        print("3.Actualizar Mascotas")
        print("4.Eliminar Mascotas")
        print("5.Volver")
        opcion_tomada_mmascotas=input("Elija una opcion: ")
        if opcion_tomada_mmascotas == "1":
            sistemas.registrar_mascota()
        elif opcion_tomada_mmascotas == "2":
            sistemas.ver_mascota()
        elif opcion_tomada_mmascotas == "3":
            sistemas.actualizar_mascota()
        elif opcion_tomada_mmascotas == "4":
            sistemas.eliminar_mascota()
        elif opcion_tomada_mmascotas== "5":
            break
        else:
            print("Opcion Invalida")

#MENU PRODUCTOS
def menu_producto():
    while True:
        print("\n"+"-"*50)
        print("\n           Bienvenido al Menu de Productos")
        print("\n"+"-"*50)
        print("1.Registrar Producto")
        print("2.Mostrar listado de Productos")
        print("3.Actualizar Productos")
        print("4.Eliminar Productos")
        print("5.Volver")
        opcion_tomada_mproducto=input("Elija una opcion: ")
        if opcion_tomada_mproducto == "1":
            sistemas.registrar_producto()
        elif opcion_tomada_mproducto == "2":
            sistemas.ver_producto()
        elif opcion_tomada_mproducto == "3":
            sistemas.actualizar_producto()
        elif opcion_tomada_mproducto == "4":
            sistemas.eliminar_producto()
        elif opcion_tomada_mproducto == "5":
            break
        else:
            print("Opcion Invalida")

#MENU VETERINARIOS
def menu_veterinario():
    while True:
        print("\n"+"-"*50)
        print("\n           Bienvenido al Menu de Veterinarios")
        print("\n"+"-"*50)
        print("1.Registrar Veterinario")
        print("2.Mostrar listado de Veterinarios")
        print("3.Actualizar Veterinarios")
        print("4.Eliminar Veterinarios")
        print("5.Volver")
        opcion_tomada_mveterinario=input("Elija una opcion: ")
        if opcion_tomada_mveterinario == "1":
            sistemas.registrar_veterinario()
        elif opcion_tomada_mveterinario == "2":
            sistemas.ver_veterinario()
        elif opcion_tomada_mveterinario == "3":
            sistemas.actualizar_veterinario()
        elif opcion_tomada_mveterinario == "4":
            sistemas.eliminar_veterinario()
        elif opcion_tomada_mveterinario == "5":
            break
        else:
            print("Opcion Invalida")

#MENU TURNOS

def menu_turno():
    while True:
        print("\n"+"-"*50)
        print("\n           Bienvenido al Menu de Turnos ")
        print("\n"+"-"*50)
        print("1.Registrar Turno")
        print("2.Mostrar Turno")
        print("3.Mostrar Turnos por Veterinario")
        print("4.Mostrar Turnos por Mascota")
        print("5.Eliminar Turno")
        print("6.Volver")
        opcion_tomada=input("Elija una opcion: ")
        if opcion_tomada == "1":
            sistemas.registrar_turno()
        elif opcion_tomada == "2":
            sistemas.ver_turno()
        elif opcion_tomada == "3":
            sistemas.listado_veterinarios()
        elif opcion_tomada == "4":
            sistemas.listado_mascota()
        elif opcion_tomada == "5":
            sistemas.eliminar_turno()
        elif opcion_tomada == "6":
            break
        else :
            print("Opcion invalida")

#MENU VENTAS

def menu_ventas():
    while True:
        print("\n"+"-"*50)
        print("\n           Bienvenido al Menu de Ventas")
        print("\n"+"-"*50)
        print("1.Registrar Venta")
        print("2.Mostrar listado de Ventas")
        print("3.Ver Total por Cliente")
        print("4.Volver")
        opcion_tomada_mventa=input("Elija una opcion: ")
        if opcion_tomada_mventa == "1":
            sistemas.registrar_venta()
        elif opcion_tomada_mventa == "2":
            sistemas.ver_venta()
        elif opcion_tomada_mventa == "3":
            sistemas.ventas_por_cliente()
        elif opcion_tomada_mventa == "4":
            break
        else:
            print("Opcion Invalida")

menu_principal()



