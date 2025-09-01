from fastapi import FastAPI
from fastapi.responses import JSONResponse
from mangum import Mangum

description = """
API
"""
tags_metadata = [
    {
        "name": "Authentication",
        "description": "Endpoint for authenticating with the API",
    },

]

app = FastAPI(title="FastAPI Serverless",
    description=description,
    version="1.0",
    openapi_url="/docs/openapi.json",
    docs_url='/docs',
    redoc_url='/redoc',
    openapi_tags=tags_metadata)

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI Serverless!"}

@app.get("/health")
async def health_check():
    return JSONResponse(
        status_code=200,
        content={"status": "healthy", "service": "fastapi-serverless"}
    )

@app.get("/api/v1/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

handler = Mangum(app)