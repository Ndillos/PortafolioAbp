from cliente import ClienteRegular, ClientePremium, ClienteCorporativo
from funciones import generar_id, buscar_cliente, email_existe
from persistencia import guardar_clientes, cargar_clientes
from log import registrar_accion


clientes = cargar_clientes()

if not clientes:
    clientes = [
        ClienteRegular(1, "Raffaella Carra", "rlella@mail.com", "0303456"),
        ClientePremium(2, "Luis Soto", "luis@mail.com", "87654321"),
        ClienteCorporativo(3, "Bulma Hakase", "pikaingeniera@mail.com", "11223344", "CapsuleCorp"),
        ClienteRegular(4, "Avatar Ang", "pelao@caezaeflecha.es", "55667788")
    ]

def agregar_cliente():
    try:
        nombre = input("Nombre: ").strip()
        email = input("Email: ").strip().lower()
        if email_existe(clientes, email):
            print("Error: ya existe un cliente con ese email")
            return
        telefono = input("Teléfono (solo números): ")
                
        tipo = input("Tipo (regular/premium/corporativo): ").lower()
        id_cliente = generar_id(clientes)
        if tipo == "regular":
            cliente = ClienteRegular(id_cliente, nombre, email, telefono)
        elif tipo == "premium":
            cliente = ClientePremium(id_cliente, nombre, email, telefono)
        elif tipo == "corporativo":
            empresa = input("Empresa: ")
            cliente = ClienteCorporativo(id_cliente, nombre, email, telefono, empresa)
        else:
            print("Tipo inválido")
            return
        clientes.append(cliente)
        guardar_clientes(clientes)
        print("Cliente agregado correctamente")
        registrar_accion(f"Cliente creado - ID:{cliente.id_cliente} - Email:{cliente.email} - Tipo:{cliente.tipo}")

    except ValueError as e:
        print("Error:", e)

def mostrar_clientes():
    for cliente in clientes:
        print(cliente)

def eliminar_cliente():
    try:
        id_cliente = int(input("Ingrese ID a eliminar: "))
        cliente = buscar_cliente(clientes, id_cliente)
        if cliente:
            clientes.remove(cliente)
            guardar_clientes(clientes)

            print("Cliente eliminado")
            registrar_accion(f"Cliente eliminado - ID:{cliente.id_cliente}")
        else:
            print("Cliente no encontrado")
    except ValueError:
        print("ID inválido")

def editar_cliente():
    try:
        id_cliente = int(input("Ingrese ID a editar: "))
        cliente = buscar_cliente(clientes, id_cliente)
        if not cliente:
            print("Cliente no encontrado")
            return

        cambios = False

        nuevo_nombre = input("Nuevo nombre: ").strip()
        if nuevo_nombre:
            cliente.nombre = cliente.validar_nombre(nuevo_nombre)
            cambios = True

        nuevo_email = input("Nuevo email: ").strip().lower()
        if nuevo_email:
            for c in clientes:
                if c.email == nuevo_email and c.id_cliente != cliente.id_cliente:
                    print("Error: ya existe un cliente con ese email")
                    return
            cliente.email = cliente.validar_email(nuevo_email)
            cambios = True

        telefono = input("Nuevo teléfono: ").strip()
        if telefono:
            cliente.telefono = cliente.validar_telefono(telefono)
            cambios = True

        if not cambios:
            print("No se realizaron cambios")
            return

        guardar_clientes(clientes)
        print("Cliente actualizado")
        registrar_accion(f"Cliente editado - ID:{cliente.id_cliente}")

    except ValueError as e:
        print("Error:", e)



def ver_beneficio_cliente():
    try:
        id_cliente = int(input("Ingrese ID del cliente: "))
        cliente = buscar_cliente(clientes, id_cliente)

        if not cliente:
            print("Cliente no encontrado")
            return

        print("Beneficio:", cliente.obtener_beneficio())

    except ValueError:
        print("ID inválido")
