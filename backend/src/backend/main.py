from fastapi import FastAPI

app = FastAPI(title="Distance Exams Proctor API")

@app.get("/health")
def health():
    return {"status": "ok"}