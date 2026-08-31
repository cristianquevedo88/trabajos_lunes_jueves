from fastapi import FastAPI

from routers import recursos_humanos

app = FastAPI(
    title="API de Nómina - Recursos Humanos",
    description="Simula el cálculo de nómina mensual sin base de datos.",
    version="1.0.0",
)

app.include_router(recursos_humanos.router)


@app.get("/")
def root():
    return {"mensaje": "API de Nómina funcionando."}
