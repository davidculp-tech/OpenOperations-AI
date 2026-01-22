from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class OperationalMetric(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    site_id: str = Field(index=True)  # e.g., "Site_12" 
    vendor: str
    amount: float
    category: str
    risk_score: int
    risk_summary: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    processed_file: str