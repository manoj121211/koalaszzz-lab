from fastapi import FastAPI

app = FastAPI(title="Koalaszzz Trade Backend")

@app.get("/")
def root():
    return {"status": "Koalaszzz backend running", "engine": "online"}
