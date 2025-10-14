import random
import time
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class StorageMetricsGenerator:
    """
    Generates synthetic storage metrics for virtual storage nodes
    Simulates realistic NetApp-like storage performance data
    """
    
    def __init__(self, num_nodes: int = 5):
        self.num_nodes = num_nodes
        self.nodes = {}
        self.metrics_history = {}
        self._initialize_nodes()
    
    def _initialize_nodes(self):
        """Initialize storage nodes with base configurations"""
        node_types = ['SSD', 'NVMe', 'HDD', 'Hybrid']
        node_sizes = ['1TB', '2TB', '4TB', '8TB', '16TB']
        
        for i in range(1, self.num_nodes + 1):
            node_id = f"node-{i}"
            self.nodes[node_id] = {
                'id': node_id,
                'type': random.choice(node_types),
                'size': random.choice(node_sizes),
                'location': f"Rack-{random.randint(1, 10)}-U{random.randint(1, 42)}",
                'base_iops': random.randint(100, 1000),
                'base_throughput': random.randint(50, 200),
                'base_latency': random.uniform(1.0, 10.0),
                'base_utilization': random.randint(20, 80)
            }
            self.metrics_history[node_id] = []
    
    def _calculate_health_status(self, utilization: float, latency: float, iops: float) -> str:
        """Calculate health status based on metrics"""
        if utilization > 90 or latency > 15 or iops < 50:
            return "Critical"
        elif utilization > 75 or latency > 10 or iops < 100:
            return "Warning"
        else:
            return "OK"
    
    def _get_health_color(self, status: str) -> str:
        """Get Bootstrap color class for health status"""
        colors = {
            "OK": "success",
            "Warning": "warning", 
            "Critical": "danger"
        }
        return colors.get(status, "secondary")
    
    def _generate_realistic_metrics(self, node_id: str) -> Dict:
        """Generate realistic metrics for a specific node"""
        node = self.nodes[node_id]
        
        # Add some realistic variation and trends
        time_factor = time.time() / 1000  # Slow time progression
        
        # IOPS with realistic variation
        iops_variation = random.uniform(0.8, 1.2)
        iops = int(node['base_iops'] * iops_variation + 
                  random.randint(-50, 50) + 
                  int(20 * (time_factor % 10) / 10))  # Cyclical pattern
        
        # Throughput (MB/s)
        throughput_variation = random.uniform(0.7, 1.3)
        throughput = round(node['base_throughput'] * throughput_variation + 
                          random.uniform(-20, 20), 1)
        
        # Latency (ms) - inversely related to performance
        latency_variation = random.uniform(0.5, 2.0)
        latency = round(node['base_latency'] * latency_variation + 
                       random.uniform(-2, 2), 1)
        
        # Utilization (%)
        utilization_variation = random.uniform(0.8, 1.2)
        utilization = round(node['base_utilization'] * utilization_variation + 
                           random.uniform(-10, 10), 1)
        utilization = max(0, min(100, utilization))  # Clamp between 0-100
        
        # Calculate health status
        health_status = self._calculate_health_status(utilization, latency, iops)
        
        return {
            'node_id': node_id,
            'iops': iops,
            'read_throughput': round(throughput * random.uniform(0.4, 0.6), 1),
            'write_throughput': round(throughput * random.uniform(0.4, 0.6), 1),
            'total_throughput': throughput,
            'latency': latency,
            'utilization': utilization,
            'health_status': health_status,
            'health_color': self._get_health_color(health_status),
            'timestamp': datetime.now().isoformat(),
            'node_info': {
                'type': node['type'],
                'size': node['size'],
                'location': node['location']
            }
        }
    
    def get_current_metrics(self) -> List[Dict]:
        """Get current metrics for all nodes"""
        all_metrics = []
        
        for node_id in self.nodes:
            metrics = self._generate_realistic_metrics(node_id)
            all_metrics.append(metrics)
            
            # Store in history (keep last 100 entries)
            self.metrics_history[node_id].append(metrics)
            if len(self.metrics_history[node_id]) > 100:
                self.metrics_history[node_id].pop(0)
        
        return all_metrics
    
    def get_node_metrics(self, node_id: str) -> Optional[Dict]:
        """Get current metrics for a specific node"""
        if node_id not in self.nodes:
            return None
        
        return self._generate_realistic_metrics(node_id)
    
    def get_historical_metrics(self, node_id: str, minutes: int = 10) -> List[Dict]:
        """Get historical metrics for a specific node"""
        if node_id not in self.metrics_history:
            return []
        
        cutoff_time = datetime.now() - timedelta(minutes=minutes)
        historical = []
        
        for metrics in self.metrics_history[node_id]:
            metrics_time = datetime.fromisoformat(metrics['timestamp'])
            if metrics_time >= cutoff_time:
                historical.append(metrics)
        
        return historical
    
    def add_node(self, node_id: str, node_type: str = "SSD", size: str = "1TB") -> bool:
        """Add a new storage node"""
        if node_id in self.nodes:
            return False
        
        self.nodes[node_id] = {
            'id': node_id,
            'type': node_type,
            'size': size,
            'location': f"Rack-{random.randint(1, 10)}-U{random.randint(1, 42)}",
            'base_iops': random.randint(100, 1000),
            'base_throughput': random.randint(50, 200),
            'base_latency': random.uniform(1.0, 10.0),
            'base_utilization': random.randint(20, 80)
        }
        self.metrics_history[node_id] = []
        return True
    
    def remove_node(self, node_id: str) -> bool:
        """Remove a storage node"""
        if node_id not in self.nodes:
            return False
        
        del self.nodes[node_id]
        del self.metrics_history[node_id]
        return True

# Example usage and testing
if __name__ == "__main__":
    generator = StorageMetricsGenerator(num_nodes=3)
    
    print("Storage Metrics Generator Test")
    print("=" * 50)
    
    # Test current metrics
    metrics = generator.get_current_metrics()
    for metric in metrics:
        print(f"Node: {metric['node_id']}")
        print(f"  IOPS: {metric['iops']}")
        print(f"  Throughput: {metric['total_throughput']} MB/s")
        print(f"  Latency: {metric['latency']} ms")
        print(f"  Utilization: {metric['utilization']}%")
        print(f"  Health: {metric['health_status']}")
        print()
