# Cloud Storage Performance & Health Monitoring Dashboard

A real-time web-based dashboard that simulates and visualizes cloud storage performance metrics, inspired by NetApp's data infrastructure systems.

Built using Python (Flask), Chart.js, and Bootstrap, this project demonstrates cloud monitoring, backend API design, and deployable web development.

## Features

**Real-time monitoring** of synthetic cloud storage metrics:
- IOPS (Input/Output Operations per Second)  
- Throughput (MB/s)  
- Latency (ms)  
- Node health status (OK / Warning / Critical)

**Interactive web dashboard**
- Live charts powered by Chart.js  
- Dynamic health table for simulated storage nodes  
- Color-coded performance visualization

**Cloud-ready architecture**
- Flask REST API backend  
- Frontend built with HTML, JS, and Bootstrap  
- Deployable on Render / Heroku / Railway  
- Includes Dockerfile and Procfile for containerized or server-based deployment  

**Tech Stack**
- Backend: Python (Flask, Gunicorn)
- Frontend: HTML5, JavaScript (Chart.js), Bootstrap 5, CSS3
- Deployment: Render / Docker / Gunicorn
- Version Control: Git & GitHub

---

## Project Structure

```
CloudStorageDashboard/
├── app.py                 # Main Flask application
├── metrics_generator.py   # Synthetic metrics generator
├── templates/
│   └── index.html         # Frontend dashboard template
├── static/
│   ├── script.js          # Chart.js + fetch logic
│   └── style.css          # Custom UI styling
├── requirements.txt       # Python dependencies
├── Procfile              # Deployment instruction for Render/Heroku
├── Dockerfile            # Optional Docker container setup
└── README.md             # Project documentation
```

---

## Installation & Setup (Local)

### Clone the repository
```bash
git clone https://github.com/yuganshsuryavanshi/cloud-storage-dashboard.git
cd cloud-storage-dashboard
```

### Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run the Flask app
```bash
python app.py
```

### Open in browser
Go to http://127.0.0.1:5000/

## Deployment

### Render
1. Push your project to GitHub
2. Go to https://render.com
3. Create a New Web Service
4. Set:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Click Deploy

### Docker
```bash
docker build -t cloud-storage-dashboard .
docker run -p 5000:5000 cloud-storage-dashboard
```

---

## Future Enhancements

- Add Prometheus metrics endpoint (`/metrics`)
- Integrate SQLite logging for long-term data tracking
- Implement login authentication for dashboard access
- Add AI-based anomaly detection (predict critical failures)

## Author

**Yugansh Suryavanshi**  
Former Associate Analyst at Deloitte | MSc Computing Science @ UCC  
Email: yuganshsuryavanshi@gmail.com  
