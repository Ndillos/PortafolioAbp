from Modulos.datos_basicos import ingresar_usuario
from Modulos.datos_basicos import eliminar_usuario
from Modulos.datos_basicos import buscar_usuario_por_nombre
from Modulos.datos_basicos import listar_nombres_usuarios
from Modulos.datos_basicos import clasificar_edades
usuarios = [
    {
        "nombre": "Harry Potter",
        "edad": 13,
        "email": "caezaetrueno@mail.com",
        "ocupacion": "Estudiante",
    },
    {
        "nombre": "Ramon Valdés",
        "edad": 54,
        "email": "monchito_01@mail.com",
        "ocupacion": "Boxeador",
    },
    {
        "nombre": "Lucia Iriarte",
        "edad": 102,
        "email": "bellaquita73@mail.com",
        "ocupacion": "Hechicera",
    },{
        "nombre": "King Kong",
        "edad": 33,
        "email": "r3y_ch4ng0@mail.com",
        "ocupacion": "Guarda Parques",
    }]

#siempre recuerda lo mucho que te costo esto
# eres muy malo diferenciando ([{}])
emails_registrados = {u["email"] for u in usuarios}

while True:
    print("""
       MENU
    1. Ingresar nuevo usuario
    2. Borrar usuario
    3. Buscar usuario por nombre
    4. Mostrar lista con nombres de usuario
    5. Salir
              
    """)
    opcion = input("selecione una opcion: ")
    if opcion == "1": 
        ingresar_usuario(usuarios, emails_registrados)
    elif opcion == "2":
        eliminar_usuario(usuarios,emails_registrados)
    elif opcion == "3":
        usuario = buscar_usuario_por_nombre(usuarios)        
        if usuario:
            clasificar_edades(usuario["edad"])       
    elif opcion == "4":
        listar_nombres_usuarios(usuarios)
    elif opcion == "5":
        print("Vuelvas prontos")
        break
    else:
        print("Selecciona una opcion valida, payaso ")