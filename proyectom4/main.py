from gestor_clientes import agregar_cliente, mostrar_clientes, eliminar_cliente, editar_cliente, ver_beneficio_cliente

def menu():
    while True:
        print("""
                MENÚ 
        1. Mostrar clientes
        2. Agregar cliente
        3. Editar cliente (datos invalidos no realizaran cambios)
        4. Eliminar cliente
        5. Ver beneficios
        6. Salir""")

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            mostrar_clientes()
        elif opcion == "2":
            agregar_cliente()
        elif opcion == "3":
            editar_cliente()
        elif opcion == "4":
            eliminar_cliente()
        elif opcion == "5":
            ver_beneficio_cliente()    
        elif opcion == "6":
            break
        else:
            print("Opción inválida")

menu()

