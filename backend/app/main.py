from fastapi import FastAPI


app = FastAPI(title="Trekker Management Application")

@app.get("/")
def home():
    return {"Status": "Server is online"}

