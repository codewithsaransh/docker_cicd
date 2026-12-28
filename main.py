from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def home():
    return {"message": "hello i am app."}

@app.get("/hello")
def hello():
    return {"message": "hello again."}