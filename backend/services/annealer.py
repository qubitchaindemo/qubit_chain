from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import heapq


class NetworkGraph(BaseModel):
    """Lightning Network graph representation."""
    nodes: List[str]
    edges: List[Dict[str, Any]]  # { "u": str, "v": str, "capacity": int, "fee": int, "latency": float }


class AnnealerClient:
    """Abstract base class for annealing-based route optimization."""
    
    def find_optimal_route(
        self,
        graph: NetworkGraph,
        source_node: str,
        target_node: str,
        amount_sats: int
    ) -> Dict[str, Any]:
        """
        Find optimal route using annealing optimization.
        
        Returns:
            Dict with "route", "total_fee_sats", and "annealer_backend"
        """
        raise NotImplementedError


class MockAnnealerClient(AnnealerClient):
    """Mock annealing client using Dijkstra-like algorithm for demo."""
    
    def __init__(self, alpha: float = 1.0, beta: float = 0.1, gamma: float = 0.01):
        """
        Initialize mock annealer with weight parameters.
        
        Args:
            alpha: Weight for total fee
            beta: Weight for hop count
            gamma: Weight for total latency
        """
        self.alpha = alpha
        self.beta = beta
        self.gamma = gamma
    
    def find_optimal_route(
        self,
        graph: NetworkGraph,
        source_node: str,
        target_node: str,
        amount_sats: int
    ) -> Dict[str, Any]:
        """
        Find optimal route using weighted graph search.
        
        Uses a modified Dijkstra algorithm that minimizes:
        alpha * total_fee + beta * hop_count + gamma * total_latency
        """
        # Build adjacency list
        adjacency: Dict[str, List[Dict[str, Any]]] = {node: [] for node in graph.nodes}
        
        for edge in graph.edges:
            u = edge["u"]
            v = edge["v"]
            fee = edge.get("fee", 0)
            latency = edge.get("latency", 0.0)
            capacity = edge.get("capacity", 0)
            
            # Skip edges that can't handle the amount
            if capacity < amount_sats:
                continue
            
            # Weight combines fee, hop (1), and latency
            weight = self.alpha * fee + self.beta * 1.0 + self.gamma * latency
            
            adjacency[u].append({
                "to": v,
                "fee": fee,
                "latency": latency,
                "weight": weight
            })
            
            # Add reverse edge (bidirectional)
            adjacency[v].append({
                "to": u,
                "fee": fee,
                "latency": latency,
                "weight": weight
            })
        
        # Dijkstra's algorithm with custom weights
        dist: Dict[str, float] = {node: float('inf') for node in graph.nodes}
        prev: Dict[str, Optional[str]] = {node: None for node in graph.nodes}
        dist[source_node] = 0.0
        
        pq = [(0.0, source_node)]
        visited = set()
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            if current in visited:
                continue
            
            visited.add(current)
            
            if current == target_node:
                break
            
            for neighbor_info in adjacency.get(current, []):
                neighbor = neighbor_info["to"]
                weight = neighbor_info["weight"]
                
                if neighbor in visited:
                    continue
                
                new_dist = current_dist + weight
                
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    prev[neighbor] = current
                    heapq.heappush(pq, (new_dist, neighbor))
        
        # Reconstruct path
        if prev[target_node] is None and source_node != target_node:
            # No path found
            return {
                "route": [],
                "total_fee_sats": 0,
                "annealer_backend": "mock"
            }
        
        path = []
        current = target_node
        while current is not None:
            path.append(current)
            current = prev[current]
        
        path.reverse()
        
        # Calculate total fee along the path
        total_fee = 0
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            for edge in graph.edges:
                if (edge["u"] == u and edge["v"] == v) or (edge["u"] == v and edge["v"] == u):
                    total_fee += edge.get("fee", 0)
                    break
        
        return {
            "route": path,
            "total_fee_sats": total_fee,
            "annealer_backend": "mock",
            "metadata": {
                "path_length": len(path),
                "distance": dist[target_node] if target_node in visited else float('inf')
            }
        }
