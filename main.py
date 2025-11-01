from fastapi import FastAPI, Depends, HTTPException, Query, Body
from typing import Annotated as TypedAnnotated
from models import ModelA, ModelB, QueryModel


app = FastAPI(title="Query Params Discriminated Union Demo")

@app.get("/query")
async def get_query(
    model: TypedAnnotated[QueryModel, Query()]
):
    """
    GET endpoint that accepts discriminated union query parameters.
    
    For ModelA, use: ?type=a&value_a=hello&count=5
    For ModelB, use: ?type=b&value_b=world&score=3.14
    """
    return {
        "received_model": model.model_dump(),
        "model_type": type(model).__name__
    }


@app.post("/query")
async def post_query(
    model: TypedAnnotated[QueryModel, Body()]
):
    """
    POST endpoint that accepts discriminated union in request body.
    
    For ModelA, send: {"type": "a", "value_a": "hello", "count": 5}
    For ModelB, send: {"type": "b", "value_b": "world", "score": 3.14}
    """
    return {
        "received_model": model.model_dump(),
        "model_type": type(model).__name__
    }


@app.get("/")
async def root():
    return {
        "message": "Welcome! Use /query endpoint with query parameters.",
        "examples": [
            "GET /query?type=a&value_a=hello&count=5",
            "GET /query?type=b&value_b=world&score=3.14"
        ]
    }

