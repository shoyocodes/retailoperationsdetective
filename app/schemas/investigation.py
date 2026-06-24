from pydantic import BaseModel
from typing import Optional


class InvestigationCreate(BaseModel):
    anomaly_description: str
    store_id: Optional[str] = None
    sku: Optional[str] = None
    priority: str = "medium"