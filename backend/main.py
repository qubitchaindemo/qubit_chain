from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
import sys
import os

from config import settings
from db import init_db, get_db
from core.models import OptimizationRequest, OptimizationJob
from core.blockchain import QubitChain, Block
from services.bsc_payment import BscPaymentVerifier
from services.ln_router import LightningRouter
from services.annealer import MockAnnealerClient
from services.jobs import OptimizationJobService

# Initialize FastAPI app
app = FastAPI(title="Qubit Chain API", version="1.0.0")

# CORS middleware
# 本番環境のフロントエンドURLは環境変数から取得可能
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    # 本番環境のURLは環境変数 FRONTEND_URL で設定可能
    *[origin for origin in os.getenv("FRONTEND_URLS", "").split(",") if origin],
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
init_db()

# Global service instances (initialized on startup)
bsc_verifier: Optional[BscPaymentVerifier] = None
ln_router: LightningRouter = None
annealer: MockAnnealerClient = None


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup."""
    global bsc_verifier, ln_router, annealer
    
    try:
        # Initialize BSC verifier (may fail if RPC is unavailable)
        bsc_verifier = BscPaymentVerifier(settings)
    except Exception as e:
        print(f"Warning: BSC verifier initialization failed: {e}")
        print("Continuing with mock payment verification...")
        bsc_verifier = None
    
    ln_router = LightningRouter()
    annealer = MockAnnealerClient()
    
    # Blockchain will be initialized per request with fresh DB session


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Qubit Chain API", "version": "1.0.0"}


@app.post("/api/optimize-route", response_model=OptimizationJob)
async def optimize_route(
    request: OptimizationRequest,
    db: Session = Depends(get_db)
):
    """
    Submit a route optimization request.
    
    Creates a job and runs it synchronously (for demo purposes).
    """
    # Create service instance with current DB session
    blockchain = QubitChain(db)
    service = OptimizationJobService(db, bsc_verifier, ln_router, annealer, blockchain)
    
    # Create job
    job = service.create_job(request)
    
    # Run job synchronously
    result = service.run_job(job.id)
    
    return result


@app.get("/api/jobs/{job_id}", response_model=OptimizationJob)
async def get_job(job_id: str, db: Session = Depends(get_db)):
    """Get job status by ID."""
    blockchain = QubitChain(db)
    service = OptimizationJobService(db, bsc_verifier, ln_router, annealer, blockchain)
    job = service.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return job


@app.get("/api/blocks", response_model=List[Block])
async def get_blocks(db: Session = Depends(get_db)):
    """Get the current blockchain."""
    chain = QubitChain(db)
    return chain.get_chain()


@app.get("/api/config/public")
async def get_public_config():
    """Get public configuration for frontend."""
    return {
        "project_bsc_receive_address": settings.PROJECT_BSC_RECEIVE_ADDRESS,
        "min_payment_amount": settings.MIN_PAYMENT_AMOUNT,
        "token_symbol": "QUBIT",
        "bsc_rpc_url": settings.BSC_RPC_URL
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
