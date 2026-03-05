from pydantic import BaseModel
from typing import List

class ResearchSummary(BaseModel):
    topic: str
    key_updates: List[str]
    dates_mentioned: List[str]
    companies_mentioned: List[str]
    sources: List[str]