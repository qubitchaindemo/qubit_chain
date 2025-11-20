import hashlib
import json
from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel
from sqlalchemy.orm import Session

from db import BlockDB
from config import settings


class Transaction(BaseModel):
    """Blockchain transaction model."""
    job_id: str
    timestamp: datetime
    user_bsc_address: str
    bsc_tx_hash: str
    ln_invoice: str
    amount_sats: int
    route: List[str]
    total_fee_sats: int
    annealer_backend: str


class Block(BaseModel):
    """Blockchain block model."""
    index: int
    timestamp: datetime
    transactions: List[Transaction]
    prev_hash: str
    nonce: int
    hash: str

    class Config:
        from_attributes = True


class QubitChain:
    """Simple blockchain implementation for Qubit Chain."""
    
    def __init__(self, db: Session):
        self.db = db
        self._chain: List[Block] = []
        self._load_chain_from_db()
    
    def _load_chain_from_db(self) -> None:
        """Load blockchain from database."""
        blocks = self.db.query(BlockDB).order_by(BlockDB.index).all()
        if not blocks:
            # Create genesis block if chain is empty
            genesis = self.create_genesis_block()
            self._chain = [genesis]
        else:
            self._chain = [self._block_from_db(b) for b in blocks]
    
    def _block_from_db(self, db_block: BlockDB) -> Block:
        """Convert database block to Block model."""
        transactions = [
            Transaction(**tx_data) for tx_data in db_block.transactions
        ]
        return Block(
            index=db_block.index,
            timestamp=db_block.timestamp,
            transactions=transactions,
            prev_hash=db_block.prev_hash,
            nonce=db_block.nonce,
            hash=db_block.hash
        )
    
    def _save_block_to_db(self, block: Block) -> None:
        """Save block to database."""
        # Check if block already exists
        existing = self.db.query(BlockDB).filter(BlockDB.hash == block.hash).first()
        if existing:
            return
        
        tx_data = [tx.dict() for tx in block.transactions]
        db_block = BlockDB(
            index=block.index,
            timestamp=block.timestamp,
            transactions=tx_data,
            prev_hash=block.prev_hash,
            nonce=block.nonce,
            hash=block.hash
        )
        self.db.add(db_block)
        self.db.commit()
    
    def create_genesis_block(self) -> Block:
        """Create the genesis block."""
        genesis = Block(
            index=0,
            timestamp=datetime.utcnow(),
            transactions=[],
            prev_hash="0" * 64,
            nonce=0,
            hash=""
        )
        genesis.hash = self.calculate_hash(genesis)
        
        # Save to DB
        self._save_block_to_db(genesis)
        return genesis
    
    def calculate_hash(self, block: Block) -> str:
        """Calculate SHA-256 hash of a block."""
        block_string = json.dumps({
            "index": block.index,
            "timestamp": block.timestamp.isoformat(),
            "transactions": [tx.dict() for tx in block.transactions],
            "prev_hash": block.prev_hash,
            "nonce": block.nonce
        }, sort_keys=True, default=str)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def add_block(self, transactions: List[Transaction]) -> Block:
        """Add a new block with transactions."""
        prev_block = self._chain[-1] if self._chain else None
        prev_hash = prev_block.hash if prev_block else "0" * 64
        index = prev_block.index + 1 if prev_block else 0
        
        # Simple proof-of-work: find nonce where hash starts with "0000"
        nonce = 0
        new_block = Block(
            index=index,
            timestamp=datetime.utcnow(),
            transactions=transactions,
            prev_hash=prev_hash,
            nonce=nonce,
            hash=""
        )
        
        # Mine the block (simple PoW)
        while True:
            new_block.nonce = nonce
            new_block.hash = self.calculate_hash(new_block)
            if new_block.hash.startswith("0000"):
                break
            nonce += 1
        
        self._chain.append(new_block)
        self._save_block_to_db(new_block)
        return new_block
    
    def get_chain(self) -> List[Block]:
        """Get the current blockchain."""
        return self._chain.copy()
    
    def get_latest_block(self) -> Optional[Block]:
        """Get the latest block in the chain."""
        return self._chain[-1] if self._chain else None
