import json
from cliente import ClienteRegular, ClientePremium, ClienteCorporativo

ARCHIVO = "clientes.json"

def guardar_clientes(clientes):
    datos = []


    for c in clientes:
        cliente_dict = {
            "id": c.id_cliente,
            "nombre": c.nombre,
            "email": c.email,
            "telefono": c.telefono,
            "tipo": c.tipo
        }
        if c.tipo == "Corporativo":
            cliente_dict["empresa"] = c.empresa

        datos.append(cliente_dict)


    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4)

def cargar_clientes():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            datos = json.load(f)

        clientes = []

        for d in datos:
            if d["tipo"] == "Regular":
                cliente = ClienteRegular(d["id"], d["nombre"], d["email"], d["telefono"])
            elif d["tipo"] == "Premium":
                cliente = ClientePremium(d["id"], d["nombre"], d["email"], d["telefono"])
            elif d["tipo"] == "Corporativo":
                cliente = ClienteCorporativo(d["id"], d["nombre"], d["email"], d["telefono"], d["empresa"])

            clientes.append(cliente)

        return clientes

    except FileNotFoundError:
        return []
