def generar_id(clientes):
    if not clientes:
        return 1
    return max(c.id_cliente for c in clientes) + 1


def buscar_cliente(clientes, id_cliente):
    for cliente in clientes:
        if cliente.id_cliente == id_cliente:
            return cliente
    return None

def email_existe(clientes, email):
    email = email.strip().lower()
    for cliente in clientes:
        if cliente.email == email:
            return True
    return False
