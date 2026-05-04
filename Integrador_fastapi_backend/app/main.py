from fastapi import FastAPI
from app.modules.producto.routers import router as producto_router
from app.modules.categoria.routers import router as categoria_router
from app.modules.cliente.routers import router as cliente_router

def create_app() -> FastAPI:
    app = FastAPI(
        title="EJ Integrador - Sist. Distribuidos - Trejo Juan Manuel",
        description="Conceptos: Path, Query, Body, Pydantic, Errores - NUEVO MODULO CLIENTE AGREGADO",
        version="2.0.0"
    )
    
    app.include_router(cliente_router)
    app.include_router(producto_router)
    app.include_router(categoria_router)
    
    return app

app = create_app()
