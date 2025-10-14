let charts = {};
let metricsHistory = {};
let refreshInterval;

const COLORS = {
    primary: '#0d6efd',
    success: '#198754',
    warning: '#ffc107',
    danger: '#dc3545',
    info: '#0dcaf0'
};

const CHART_COLORS = [
    '#0d6efd', '#198754', '#ffc107', '#dc3545', '#6f42c1',
    '#fd7e14', '#20c997', '#e83e8c', '#6c757d', '#0dcaf0'
];

function initDashboard() {
    loadMetrics();
    setupCharts();
    startAutoRefresh();
}

function loadMetrics() {
    fetch('/api/metrics')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                updateMetricsTable(data.data);
                updateCharts(data.data);
                updateLastUpdateTime();
                updateConnectionStatus(true);
                updateNodeCount(data.data.length);
            } else {
                console.error('Failed to load metrics:', data.error);
                updateConnectionStatus(false);
            }
        })
        .catch(error => {
            console.error('Error loading metrics:', error);
            updateConnectionStatus(false);
        });
}

function updateMetricsTable(metrics) {
    const tbody = document.getElementById('metricsTable');
    tbody.innerHTML = '';

    metrics.forEach(metric => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td><strong>${metric.node_id}</strong></td>
            <td><span class="badge bg-secondary">${metric.node_info.type}</span></td>
            <td><small class="text-muted">${metric.node_info.location}</small></td>
            <td><span class="badge bg-info">${metric.iops}</span></td>
            <td>${metric.read_throughput}</td>
            <td>${metric.write_throughput}</td>
            <td>${metric.latency}</td>
            <td>
                <div class="progress" style="height: 20px;">
                    <div class="progress-bar bg-${getUtilizationColor(metric.utilization)}" 
                         style="width: ${metric.utilization}%">
                        ${metric.utilization}%
                    </div>
                </div>
            </td>
            <td>
                <span class="badge bg-${metric.health_color}">
                    <i class="fas fa-circle me-1"></i>
                    ${metric.health_status}
                </span>
            </td>
            <td>
                <button class="btn btn-sm btn-outline-primary" onclick="viewNodeDetails('${metric.node_id}')">
                    <i class="fas fa-eye"></i>
                </button>
            </td>
        `;
        tbody.appendChild(row);
    });
}

function getUtilizationColor(utilization) {
    if (utilization >= 90) return 'danger';
    if (utilization >= 75) return 'warning';
    return 'success';
}

function setupCharts() {
    const chartConfig = {
        type: 'line',
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true
                }
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            }
        }
    };

    charts.iops = new Chart(document.getElementById('iopsChart'), {
        ...chartConfig,
        data: {
            labels: [],
            datasets: []
        }
    });

    charts.throughput = new Chart(document.getElementById('throughputChart'), {
        ...chartConfig,
        data: {
            labels: [],
            datasets: []
        }
    });

    charts.latency = new Chart(document.getElementById('latencyChart'), {
        ...chartConfig,
        data: {
            labels: [],
            datasets: []
        }
    });

    charts.utilization = new Chart(document.getElementById('utilizationChart'), {
        ...chartConfig,
        data: {
            labels: [],
            datasets: []
        }
    });
}

function updateCharts(metrics) {
    const now = new Date().toLocaleTimeString();
    
    metrics.forEach((metric, index) => {
        const nodeId = metric.node_id;
        const color = CHART_COLORS[index % CHART_COLORS.length];
        
        if (!metricsHistory[nodeId]) {
            metricsHistory[nodeId] = {
                iops: [],
                throughput: [],
                latency: [],
                utilization: [],
                labels: []
            };
        }
        
        const history = metricsHistory[nodeId];
        history.labels.push(now);
        history.iops.push(metric.iops);
        history.throughput.push(metric.total_throughput);
        history.latency.push(metric.latency);
        history.utilization.push(metric.utilization);
        
        if (history.labels.length > 20) {
            history.labels.shift();
            history.iops.shift();
            history.throughput.shift();
            history.latency.shift();
            history.utilization.shift();
        }
    });
    
    updateChartData('iops', 'IOPS');
    updateChartData('throughput', 'Throughput (MB/s)');
    updateChartData('latency', 'Latency (ms)');
    updateChartData('utilization', 'Utilization (%)');
}

function updateChartData(chartType, label) {
    const chart = charts[chartType];
    const datasets = [];
    
    Object.keys(metricsHistory).forEach((nodeId, index) => {
        const history = metricsHistory[nodeId];
        const color = CHART_COLORS[index % CHART_COLORS.length];
        
        datasets.push({
            label: nodeId,
            data: history[chartType],
            borderColor: color,
            backgroundColor: color + '20',
            tension: 0.4,
            fill: false
        });
    });
    
    chart.data.labels = metricsHistory[Object.keys(metricsHistory)[0]]?.labels || [];
    chart.data.datasets = datasets;
    chart.update('none');
}

function startAutoRefresh() {
    refreshInterval = setInterval(loadMetrics, 3000);
}

function refreshMetrics() {
    loadMetrics();
}

function viewNodeDetails(nodeId) {
    fetch(`/api/node/${nodeId}`)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert(`Node Details for ${nodeId}:\n\n` +
                      `IOPS: ${data.data.iops}\n` +
                      `Read Throughput: ${data.data.read_throughput} MB/s\n` +
                      `Write Throughput: ${data.data.write_throughput} MB/s\n` +
                      `Latency: ${data.data.latency} ms\n` +
                      `Utilization: ${data.data.utilization}%\n` +
                      `Health: ${data.data.health_status}\n` +
                      `Type: ${data.data.node_info.type}\n` +
                      `Size: ${data.data.node_info.size}\n` +
                      `Location: ${data.data.node_info.location}`);
            }
        })
        .catch(error => console.error('Error fetching node details:', error));
}

function updateLastUpdateTime() {
    document.getElementById('lastUpdate').textContent = 
        `Last Update: ${new Date().toLocaleTimeString()}`;
}

function updateConnectionStatus(connected) {
    const statusElement = document.getElementById('connectionStatus');
    if (connected) {
        statusElement.className = 'badge bg-success';
        statusElement.textContent = 'Connected';
    } else {
        statusElement.className = 'badge bg-danger';
        statusElement.textContent = 'Disconnected';
    }
}

function updateNodeCount(count) {
    document.getElementById('nodeCount').textContent = `${count} Nodes`;
}

document.addEventListener('DOMContentLoaded', initDashboard);
