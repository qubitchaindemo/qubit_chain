from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class OptimizationRequest(BaseModel):
    """Request model for route optimization."""
    ln_invoice: str
    amount_sats: int
    source_node: str
    target_node: str
    bsc_tx_hash: str


class RouteResult(BaseModel):
    """Result of route optimization."""
    nodes: List[str]
    total_fee_sats: int
    metadata: Dict[str, Any]


class OptimizationJob(BaseModel):
    """Optimization job response model."""
    id: str
    status: str  # Literal["pending", "running", "succeeded", "failed"]
    route: Optional[List[str]] = None
    total_fee_sats: Optional[int] = None
    error_message: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
