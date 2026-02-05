from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import os
from datetime import datetime

app = FastAPI(title="Mayorista API", version="1.0.0")

@app.get("/")
async def root():
    """Endpoint raíz"""
    return {
        "message": "🚀 Mayorista API",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "environment": os.getenv("ENVIRONMENT", "development")
    }

@app.get("/health")
async def health():
    """Health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/products")
async def get_products():
    """Endpoint de productos (ejemplo)"""
    return {
        "products": [
            {"id": 1, "name": "Producto A", "price": 100},
            {"id": 2, "name": "Producto B", "price": 200},
            {"id": 3, "name": "Producto C", "price": 300}
        ]
    }

@app.get("/api/info")
async def get_info(request: Request):
    """Información de la request"""
    return {
        "client_host": request.client.host,
        "headers": dict(request.headers),
        "url": str(request.url),
        "method": request.method
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)