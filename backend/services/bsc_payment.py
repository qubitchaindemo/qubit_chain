from typing import Dict, Any
from web3 import Web3

from config import Settings

# Standard ERC20 Transfer event signature
TRANSFER_EVENT_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"

# ERC20 ABI (only Transfer event needed)
ERC20_ABI = [
    {
        "anonymous": False,
        "inputs": [
            {"indexed": True, "name": "from", "type": "address"},
            {"indexed": True, "name": "to", "type": "address"},
            {"indexed": False, "name": "value", "type": "uint256"}
        ],
        "name": "Transfer",
        "type": "event"
    }
]


class BscPaymentVerifier:
    """BSC20 token payment verifier using web3.py."""
    
    def __init__(self, settings: Settings):
        """
        Initialize BSC payment verifier.
        
        Args:
            settings: Application settings containing BSC configuration
        """
        self.settings = settings
        self.w3 = Web3(Web3.HTTPProvider(settings.BSC_RPC_URL))
        
        if not self.w3.is_connected():
            raise ConnectionError(f"Failed to connect to BSC RPC: {settings.BSC_RPC_URL}")
    
    def verify_payment(
        self,
        tx_hash: str,
        min_amount: int
    ) -> Dict[str, Any]:
        """
        Verify BSC20 token payment transaction.
        
        Args:
            tx_hash: Transaction hash to verify
            min_amount: Minimum payment amount required
        
        Returns:
            Dict with verification result:
            {
                "ok": bool,
                "from_address": str (if ok),
                "to_address": str (if ok),
                "amount": int (if ok),
                "error": str (if not ok)
            }
        """
        try:
            # Fetch transaction receipt
            receipt = self.w3.eth.get_transaction_receipt(tx_hash)
            
            # Check transaction status
            if receipt.status != 1:  # 1 = success
                return {
                    "ok": False,
                    "error": "Transaction failed"
                }
            
            # Get the contract instance
            contract = self.w3.eth.contract(
                address=Web3.to_checksum_address(self.settings.BSC20_CONTRACT_ADDRESS),
                abi=ERC20_ABI
            )
            
            # Find Transfer events in logs
            transfer_events = contract.events.Transfer().process_receipt(receipt)
            
            if not transfer_events:
                return {
                    "ok": False,
                    "error": "No Transfer event found in transaction"
                }
            
            # Check each Transfer event
            for event in transfer_events:
                from_address = event.args['from']
                to_address = event.args['to']
                amount = event.args['value']
                
                # Check if payment is to our receive address
                if to_address.lower() == self.settings.PROJECT_BSC_RECEIVE_ADDRESS.lower():
                    # Check if amount meets minimum
                    if amount >= min_amount:
                        return {
                            "ok": True,
                            "from_address": from_address,
                            "to_address": to_address,
                            "amount": amount
                        }
                    else:
                        return {
                            "ok": False,
                            "error": f"Payment amount {amount} is less than minimum required {min_amount}"
                        }
            
            # No valid transfer found
            return {
                "ok": False,
                "error": f"No transfer to project address {self.settings.PROJECT_BSC_RECEIVE_ADDRESS} found"
            }
            
        except Exception as e:
            return {
                "ok": False,
                "error": f"Error verifying payment: {str(e)}"
            }
