from typing import List, Optional
from .schemas import ValidarCliente, ClienteNuevo


users_db: List[ClienteNuevo] = [] 
id_global = 1


def _existe_email_o_dni(email: str, dni: int, exclude_id: Optional[int] = None) -> bool:
    for cliente in users_db:
        if exclude_id is not None and cliente.id == exclude_id:
            continue
        if cliente.email == email or cliente.dni == dni:
            return True
    return False


def crear(data: ValidarCliente) -> ClienteNuevo:
    global id_global
    if _existe_email_o_dni(data.email, data.dni):
        raise ValueError("Email o DNI ya se encuentra registrado")
    nuevo = ClienteNuevo(id=id_global, **data.model_dump())
    users_db.append(nuevo)
    id_global += 1
    return nuevo


def obtener_todos(skip: int, limit: int, nombre: Optional[str] = None) -> List[ClienteNuevo]:
    resultado = users_db
    if nombre:
        busqueda = nombre.strip().lower()
        resultado = [
            cliente for cliente in users_db
            if busqueda in cliente.nombre.lower() or busqueda in cliente.apellido.lower()
        ]
    return resultado[skip : skip + limit]

def obtener_por_id(id) -> Optional[ClienteNuevo]:
    for c in users_db:
        if c.id == id:
            return c
    return None

def actualizar_datos_cliente(id: int, data: ValidarCliente) -> Optional[ClienteNuevo]:
    if _existe_email_o_dni(data.email, data.dni, exclude_id=id):
        raise ValueError("Email o DNI ya se encuentra registrado")
    for index, c in enumerate(users_db):
        if c.id == id:
            cliente_actualizado = ClienteNuevo(id=id, **data.model_dump())
            users_db[index] = cliente_actualizado
            return cliente_actualizado
    return None

def eliminar_usuario(id_buscado: int):
    global users_db
    original_len = len(users_db)
    users_db = [user for user in users_db if user.id != id_buscado]
    return len(users_db) < original_len #Si es menor devuelve true sino falso
        





