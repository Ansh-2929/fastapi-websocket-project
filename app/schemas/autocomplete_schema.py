from pydantic import BaseModel, Field
from typing import Optional

class AutocompleteRequest(BaseModel):
    language: str
    code: str

class AutocompleteResponse(BaseModel):
    completion: str
