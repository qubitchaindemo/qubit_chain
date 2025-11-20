from typing import Dict, Any
from services.annealer import NetworkGraph


class LightningRouter:
    """Lightning Network router service (mock implementation)."""
    
    def estimate_graph(self) -> NetworkGraph:
        """
        Return a synthetic LN-like graph.
        
        In production, this would query a real LN node or gossip data.
        """
        # Fixed graph with 8 nodes
        nodes = ["A", "B", "C", "D", "E", "F", "G", "H"]
        
        # Edges with capacity, fee (in sats), and latency (ms)
        edges = [
            {"u": "A", "v": "B", "capacity": 10_000_000, "fee": 1, "latency": 10.0},
            {"u": "A", "v": "C", "capacity": 5_000_000, "fee": 2, "latency": 15.0},
            {"u": "B", "v": "D", "capacity": 8_000_000, "fee": 1, "latency": 12.0},
            {"u": "B", "v": "E", "capacity": 6_000_000, "fee": 3, "latency": 20.0},
            {"u": "C", "v": "F", "capacity": 7_000_000, "fee": 2, "latency": 18.0},
            {"u": "D", "v": "G", "capacity": 9_000_000, "fee": 1, "latency": 11.0},
            {"u": "E", "v": "H", "capacity": 5_000_000, "fee": 4, "latency": 25.0},
            {"u": "F", "v": "G", "capacity": 4_000_000, "fee": 3, "latency": 22.0},
            {"u": "G", "v": "H", "capacity": 10_000_000, "fee": 1, "latency": 10.0},
            {"u": "C", "v": "D", "capacity": 3_000_000, "fee": 5, "latency": 30.0},
        ]
        
        return NetworkGraph(nodes=nodes, edges=edges)
    
    def get_invoice_info(self, ln_invoice: str) -> Dict[str, Any]:
        """
        Parse LN invoice or return placeholder data.
        
        In production, this would decode a real BOLT11 invoice.
        """
        # Placeholder: just return the amount from the request
        # In real implementation, decode the invoice
        return {
            "amount_sats": 0,  # Will be provided from request
            "memo": "Route optimization payment"
        }
