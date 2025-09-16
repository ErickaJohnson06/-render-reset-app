from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok", "message": "Fresh Render deploy with Python 3.12 + pinned wheels"}
