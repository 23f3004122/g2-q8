"""
Sample FastAPI application
"""
from fastapi import FastAPI
import pandas as pd
import requests

app = FastAPI(title="Dependabot Demo API")

@app.get("/")
async def root():
    return {
        "message": "Dependabot Demo API",
        "email": "23f3004122@ds.study.iitm.ac.in"
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)