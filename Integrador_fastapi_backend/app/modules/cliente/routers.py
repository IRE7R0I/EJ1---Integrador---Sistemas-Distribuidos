from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List, Optional
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])
#Crear Cliente
@router.post("/", response_model=schemas.ClienteVisibleServidor, status_code=status.HTTP_201_CREATED)
def alta_cliente(cliente: schemas.ValidarCliente):
    try:
        return services.crear(cliente)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))

@router.get("/", response_model=List[schemas.ClienteVisibleServidor], status_code=status.HTTP_200_OK)
def listar_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=50),
    nombre: Optional[str] = Query(None, min_length=1, description="Buscar por nombre o apellido")
):
    return services.obtener_todos(skip, limit, nombre)

@router.get("/{id}", response_model= schemas.ClienteVisibleServidor, status_code=status.HTTP_200_OK)
def detalle_cliente(id: int = Path(..., gt=0)):
    cliente = services.obtener_por_id(id)
    if not cliente: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente No Encontrado")
    return cliente
    
@router.put("/{id}", response_model=schemas.ClienteVisibleServidor, status_code=status.HTTP_200_OK)
def actualizar_cliente(cliente: schemas.ValidarCliente, id: int = Path(..., gt=0)):
    try:
        actualizado = services.actualizar_datos_cliente(id, cliente)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    if not actualizado: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente No Encontrado")
    return actualizado

@router.delete("/{id}")
async def eliminar_usuario(id: int = Path(..., gt=0)):
    exito = services.eliminar_usuario(id)
    if not exito:
        raise HTTPException(status_code=404, detail="No se pudo eliminar: ID no encontrado")
    return {"message": f"Usuario {id} borrado con éxito"}