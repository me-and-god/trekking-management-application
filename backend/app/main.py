from fastapi import FastAPI

from app.routers.auth import auth


app = FastAPI(title="Trekker Management Application")
app.include_router(router=auth)



@app.get("/")
def home():
    return {"Status": "Server is online"}

