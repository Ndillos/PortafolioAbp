class Cliente:
    def __init__(self, id_cliente, nombre, email, telefono):
        self.id_cliente = id_cliente
        self.nombre = self.validar_nombre(nombre)
        self.email = self.validar_email(email)
        self.telefono = self.validar_telefono(telefono)
        
    def validar_nombre(self, nombre):
        nombre = nombre.strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío")
        return nombre

    def validar_email(self, email):
        email = email.strip().lower()
        if "@" not in email or "." not in email:
            raise ValueError("Email inválido")
        return email

    def validar_telefono(self, telefono):
        telefono = telefono.strip()
        if not telefono:
            raise ValueError("El teléfono no puede estar vacío")
        if not telefono.isdigit():
            raise ValueError("El teléfono debe contener solo números")
        return telefono
    
    def obtener_beneficio(self):
        return "Sin beneficio definido"

    def __str__(self):
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Email: {self.email} | Teléfono: {self.telefono} | Tipo: {self.tipo}"


class ClienteRegular(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono):
        super().__init__(id_cliente, nombre, email, telefono)
        self.tipo = "Regular"
    def obtener_beneficio(self):
        return "Soporte técnico básico"



class ClientePremium(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono):
        super().__init__(id_cliente, nombre, email, telefono)
        self.tipo = "Premium"
    def obtener_beneficio(self):
        return "Asesoría técnica especializada"


class ClienteCorporativo(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, empresa):
        super().__init__(id_cliente, nombre, email, telefono)
        self.tipo = "Corporativo"
        self.empresa = empresa
      
    def __str__(self):
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Empresa: {self.empresa} | Email: {self.email} | Teléfono: {self.telefono} | Tipo: {self.tipo}"
    
    def obtener_beneficio(self):
        return "Planificación e integración de sistemas + asesoría técnica especializada dedicada"

