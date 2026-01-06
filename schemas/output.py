from pydantic import BaseModel
from typing import List, Optional

class ResearchRequest(BaseModel):
    query: str

class ResearchResponse(BaseModel):
    draft: str
    revision_count: int
    critique: Optional[str] = None
