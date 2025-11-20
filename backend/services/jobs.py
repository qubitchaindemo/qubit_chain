from typing import Optional
from datetime import datetime
import uuid
from sqlalchemy.orm import Session

from core.models import OptimizationRequest, OptimizationJob
from core.blockchain import QubitChain, Transaction
from services.bsc_payment import BscPaymentVerifier
from services.ln_router import LightningRouter
from services.annealer import AnnealerClient
from db import OptimizationJobDB
from config import settings


class OptimizationJobService:
    """Service for managing optimization jobs."""
    
    def __init__(
        self,
        db: Session,
        bsc_verifier: Optional[BscPaymentVerifier],
        ln_router: LightningRouter,
        annealer: AnnealerClient,
        blockchain: QubitChain
    ):
        """
        Initialize optimization job service.
        
        Args:
            db: Database session
            bsc_verifier: BSC payment verifier
            ln_router: Lightning Network router
            annealer: Annealing client
            blockchain: Qubit Chain instance
        """
        self.db = db
        self.bsc_verifier = bsc_verifier
        self.ln_router = ln_router
        self.annealer = annealer
        self.blockchain = blockchain
    
    def create_job(self, request: OptimizationRequest) -> OptimizationJob:
        """
        Create a new optimization job.
        
        Args:
            request: Optimization request
        
        Returns:
            Created job with status "pending"
        """
        job_id = str(uuid.uuid4())
        now = datetime.utcnow()
        
        db_job = OptimizationJobDB(
            id=job_id,
            status="pending",
            ln_invoice=request.ln_invoice,
            amount_sats=request.amount_sats,
            source_node=request.source_node,
            target_node=request.target_node,
            bsc_tx_hash=request.bsc_tx_hash,
            created_at=now,
            updated_at=now
        )
        
        self.db.add(db_job)
        self.db.commit()
        self.db.refresh(db_job)
        
        return OptimizationJob(
            id=db_job.id,
            status=db_job.status,
            route=None,
            total_fee_sats=None,
            error_message=None,
            created_at=db_job.created_at,
            updated_at=db_job.updated_at
        )
    
    def run_job(self, job_id: str) -> OptimizationJob:
        """
        Run an optimization job.
        
        Steps:
        1. Verify BSC20 payment
        2. Get Lightning Network graph
        3. Find optimal route using annealer
        4. Record transaction on blockchain
        5. Update job status
        
        Args:
            job_id: Job ID to run
        
        Returns:
            Updated job with result
        """
        # Get job from DB
        db_job = self.db.query(OptimizationJobDB).filter(OptimizationJobDB.id == job_id).first()
        if not db_job:
            raise ValueError(f"Job {job_id} not found")
        
        # Update status to running
        db_job.status = "running"
        db_job.updated_at = datetime.utcnow()
        self.db.commit()
        
        try:
            # Step 1: Verify BSC payment (or skip if verifier not available)
            if self.bsc_verifier is None:
                # Development mode: skip payment verification
                user_bsc_address = "0x0000000000000000000000000000000000000000"
            else:
                payment_result = self.bsc_verifier.verify_payment(
                    db_job.bsc_tx_hash,
                    settings.MIN_PAYMENT_AMOUNT
                )
                
                if not payment_result.get("ok"):
                    db_job.status = "failed"
                    db_job.error_message = payment_result.get("error", "Payment verification failed")
                    db_job.updated_at = datetime.utcnow()
                    self.db.commit()
                    return self._db_job_to_model(db_job)
                
                user_bsc_address = payment_result["from_address"]
            
            # Step 2: Get Lightning Network graph
            graph = self.ln_router.estimate_graph()
            
            # Step 3: Find optimal route
            route_result = self.annealer.find_optimal_route(
                graph,
                db_job.source_node,
                db_job.target_node,
                db_job.amount_sats
            )
            
            if not route_result.get("route"):
                db_job.status = "failed"
                db_job.error_message = "No route found between source and target nodes"
                db_job.updated_at = datetime.utcnow()
                self.db.commit()
                return self._db_job_to_model(db_job)
            
            # Step 4: Create blockchain transaction and add block
            transaction = Transaction(
                job_id=job_id,
                timestamp=datetime.utcnow(),
                user_bsc_address=user_bsc_address,
                bsc_tx_hash=db_job.bsc_tx_hash,
                ln_invoice=db_job.ln_invoice,
                amount_sats=db_job.amount_sats,
                route=route_result["route"],
                total_fee_sats=route_result["total_fee_sats"],
                annealer_backend=route_result.get("annealer_backend", "mock")
            )
            
            self.blockchain.add_block([transaction])
            
            # Step 5: Update job status to succeeded
            db_job.status = "succeeded"
            db_job.route = route_result["route"]
            db_job.total_fee_sats = route_result["total_fee_sats"]
            db_job.updated_at = datetime.utcnow()
            self.db.commit()
            
            return self._db_job_to_model(db_job)
            
        except Exception as e:
            # Handle any errors
            db_job.status = "failed"
            db_job.error_message = str(e)
            db_job.updated_at = datetime.utcnow()
            self.db.commit()
            return self._db_job_to_model(db_job)
    
    def get_job(self, job_id: str) -> Optional[OptimizationJob]:
        """
        Get job by ID.
        
        Args:
            job_id: Job ID
        
        Returns:
            Job if found, None otherwise
        """
        db_job = self.db.query(OptimizationJobDB).filter(OptimizationJobDB.id == job_id).first()
        if not db_job:
            return None
        
        return self._db_job_to_model(db_job)
    
    def _db_job_to_model(self, db_job: OptimizationJobDB) -> OptimizationJob:
        """Convert database job to Pydantic model."""
        return OptimizationJob(
            id=db_job.id,
            status=db_job.status,
            route=db_job.route,
            total_fee_sats=db_job.total_fee_sats,
            error_message=db_job.error_message,
            created_at=db_job.created_at,
            updated_at=db_job.updated_at
        )
