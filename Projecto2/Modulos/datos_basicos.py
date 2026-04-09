#para ingresar nuevos usuarios
#strip para quitar espacios 
#lower convierte todo a minusculas (por si las moscas y evitar errores)
def ingresar_usuario(usuarios, emails_registrados):
    nombre = input("Ingrese nombre: ").strip()
    try:
        edad = int(input("Ingrese edad: ").strip())
    except ValueError:        
        print("error, debe ingresar un numero")
        return
    email = input("Ingrese email: ").strip().lower()
    if email in emails_registrados:
        print("Error: el correo ya está registrado.")
        return
    ocupacion = input("Ingrese ocupación: ").strip()

    usuario = {
        "nombre": nombre,
        "edad": edad,
        "email": email,
        "ocupacion": ocupacion
    }

    usuarios.append(usuario)
    emails_registrados.add(email)
    print("Usuario ingresado correctamente.")


 #lo mismo pero al revez
def eliminar_usuario(usuarios,emails_registrados):
    nombre = input("Ingrese nombre de usuario a eliminar ").strip().lower()
    if not nombre:
        print("Nombre no ingresado.")
        return    
    for i, usuario in enumerate(usuarios):
        if usuario ["nombre"].lower() == nombre:
            emails_registrados.discard(usuario["email"])
            usuarios.pop(i)
            print("usuario eliminado")
            return
    print("usuario no encontrado")


#para buscar un loquito entre todos los loquitos
def buscar_usuario_por_nombre(usuarios):
    nombre_buscar = input("Ingrese el nombre a buscar: ").strip().lower()
    
    for usuario in usuarios:
        if usuario["nombre"].lower() == nombre_buscar:
            print("\n--- Usuario encontrado ---")
            print(f"Nombre: {usuario['nombre']}")
            print(f"Edad: {usuario['edad']}")
            print(f"Email: {usuario['email']}")
            print(f"Ocupación: {usuario['ocupacion']}")
            return usuario
    if not encontrado:
        print("Usuario no encontrado.")


#para ver a todos los loquitos
def listar_nombres_usuarios(usuarios):
    if not usuarios:
        print("No hay usuarios registrados.")
        return
    print("\n--- Lista de usuarios ---")
    for usuario in usuarios:
        print(usuario["nombre"])

#aca las famosas clasificaciones por edad  
def clasificar_edades(edad):
    if edad < 16:
        print("No habilitado  Fuera de rango laboral ")
    elif edad <= 17:
        print("Adolescente trabajador  Trabajo con restricción ")
    elif edad < 65:
        print("Adulto trabajador  Trabajo sin restricción ")
    else:
        print("Jubilado  Trabajo excepcional ")