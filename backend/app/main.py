from fastapi import FastAPI
from app.routers.admin.trek_route import admin_router
from app.routers.admin.treks import treks_router
from app.routers.auth import auth


app = FastAPI(title="Trekker Management Application")
app.include_router(router=auth)
app.include_router(router=admin_router)
app.include_router(router=treks_router)


@app.get("/")
def home():
    return {"Status": "Server is online"}



