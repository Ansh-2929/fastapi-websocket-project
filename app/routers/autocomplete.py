"""
Mock autocomplete API router for code suggestions
"""
from fastapi import APIRouter
from app.schemas.autocomplete_schema import AutocompleteRequest, AutocompleteResponse
import logging

logger = logging.getLogger("pairprog.autocomplete")

router = APIRouter()

@router.post("/autocomplete", response_model=AutocompleteResponse)
async def autocomplete(req: AutocompleteRequest):
    """
    Return a mock autocomplete completion based on the requested language for demo/testing.
    """
    # Mock logic by language for demo
    if req.language.lower() == "python":
        return {"completion": "print('Hello World')"}
    elif req.language.lower() == "javascript":
        return {"completion": "console.log('Hello World')"}
    else:
        return {"completion": "// autocomplete unavailable"}
