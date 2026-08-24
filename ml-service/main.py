from fastapi import FastAPI
from kafka_consumer import start_consumer

app = FastAPI(title="ML Gateway Service")

@app.on_event("startup")
def startup_event():
    start_consumer()

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "ml-service"}
