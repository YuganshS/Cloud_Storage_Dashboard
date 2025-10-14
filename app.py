from flask import Flask, render_template, jsonify
import json
import time
import os
from datetime import datetime
from metrics_generator import StorageMetricsGenerator

app = Flask(__name__)

# Initialize the metrics generator
metrics_generator = StorageMetricsGenerator()

@app.route('/')
def dashboard():
    """Serve the main dashboard page"""
    return render_template('index.html')

@app.route('/api/metrics')
def get_metrics():
    """API endpoint to get current storage metrics"""
    try:
        metrics = metrics_generator.get_current_metrics()
        return jsonify({
            'success': True,
            'data': metrics,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/node/<node_id>')
def get_node_metrics(node_id):
    """API endpoint to get metrics for a specific node"""
    try:
        node_metrics = metrics_generator.get_node_metrics(node_id)
        if node_metrics:
            return jsonify({
                'success': True,
                'data': node_metrics,
                'timestamp': datetime.now().isoformat()
            })
        else:
            return jsonify({
                'success': False,
                'error': f'Node {node_id} not found',
                'timestamp': datetime.now().isoformat()
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'nodes_count': len(metrics_generator.nodes)
    })

if __name__ == '__main__':
    print("Starting Cloud Storage Dashboard...")
    print("Dashboard available at: http://localhost:5000")
    print("API endpoints:")
    print("   - GET /api/metrics - Get all node metrics")
    print("   - GET /api/node/<id> - Get specific node metrics")
    print("   - GET /api/health - Health check")
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
