from fastapi import FastAPI
from app.routers.admin.trekRoute import admin_router
from app.routers.auth import auth


app = FastAPI(title="Trekker Management Application")
app.include_router(router=auth)
app.include_router(router=admin_router)


@app.get("/")
def home():
    return {"Status": "Server is online"}



