from fastapi import FastAPI
from routers import trau_hyres, trau_dales, normale

app = FastAPI(
    title="Sistemi i Parkimit - API",
    description="Backend për menaxhimin e targave me kamera",
    version="1.0.0"
)

app.include_router(trau_hyres.router, tags=["Kamera Trau Hyrës"])
app.include_router(trau_dales.router, tags=["Kamera Trau Dalës"])
app.include_router(normale.router, tags=["Kamera Normale"])

@app.get("/")
def root():
    return {"status": "running", "message": "Sistemi i Parkimit API është aktiv"}