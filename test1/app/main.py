from fastapi import FastAPI

app = FastAPI()

@app.get("/") # homepage being the endpoint

def read_root():
    return {"message": "Hello, World!"}