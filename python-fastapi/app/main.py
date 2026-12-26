from fastapi import FastAPI

app = FastAPI(title="DevOps Master API", version="1.0.0")


@app.get("/health")
def health_check():
    return {"status": "ok", "version": "1.0.0"}


@app.get("/sumar/{a}/{b}")
def sumar(a: int, b: int):
    return {"a": a, "b": b, "resultado": a + b}
