"""
Quick Start Guide for Flask Integration
Save as: FLASK_QUICKSTART.md
"""

# 🚀 FLASK INTEGRATION - QUICK START

## What Flask Adds

Instead of running Python scripts, you get:
- **Web Dashboard** - View audit trails visually
- **REST API** - Integrate with other systems
- **File Upload** - Upload complaints via web
- **Real-time Processing** - Process complaints instantly
- **Search & Filter** - Find complaints easily

---

## Installation

### Step 1: Update requirements.txt

Add Flask packages:
```bash
pip install flask==2.3.2 flask-cors==4.0.0
```

Or add to requirements.txt:
```
flask==2.3.2
flask-restful==0.3.10
flask-cors==4.0.0
```

### Step 2: Run the Flask Server

```bash
cd audit_logger_agent
python run_flask_server.py
```

### Step 3: Open Your Browser

```
http://localhost:5000
```

---

## What You Get

### 🖥️ Web Dashboard
```
http://localhost:5000/
- View all complaints
- See statistics
- Upload files
- Search complaints
```

### 📡 REST API
```
http://localhost:5000/api/

Examples:
  GET  /api/health
  POST /api/process-complaint
  GET  /api/complaints
  GET  /api/audit-trail/CMP-123
  POST /api/upload
  GET  /api/reports/compliance
```

---

## Quick Test

### Test 1: Health Check
```bash
curl http://localhost:5000/health
```

Response:
```json
{
  "status": "healthy",
  "service": "Audit Logger Agent"
}
```

### Test 2: Process Complaint
```bash
curl -X POST http://localhost:5000/api/process-complaint \
  -H "Content-Type: application/json" \
  -d '{
    "complaint_id": "CMP-2025-00089",
    "agent_id": "CLA-01",
    "workflow_step": "Complaint_Classifier",
    "category": "Delivery Delay"
  }'
```

### Test 3: List Complaints
```bash
curl http://localhost:5000/api/complaints
```

### Test 4: Get Audit Trail
```bash
curl http://localhost:5000/api/audit-trail/CMP-2025-00089
```

---

## File Structure Created

```
audit_logger_agent/
├── app/                          ← NEW
│   ├── __init__.py
│   └── routes.py
├── templates/                    ← NEW
│   └── dashboard.html
├── config.py                     ← NEW
├── run_flask_server.py          ← NEW
└── requirements.txt             ← UPDATED
```

---

## API Endpoints Reference

### Web Interface
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Dashboard |
| `/audit/<id>` | GET | View audit trail |
| `/search` | GET | Search page |
| `/reports` | GET | Reports page |

### REST API
| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/health` | GET | Health check |
| `/api/process-complaint` | POST | Process complaint |
| `/api/complaints` | GET | List complaints |
| `/api/audit-trail/<id>` | GET | Get audit trail |
| `/api/search` | GET | Search |
| `/api/upload` | POST | Upload files |
| `/api/reports/compliance` | GET | Compliance report |
| `/api/export/<id>/<format>` | GET | Export |

---

## How It Works

```
USER/SYSTEM
    │
    ├─ Opens http://localhost:5000
    │   └─ Sees dashboard
    │
    ├─ Uploads complaint files
    │   └─ Files processed automatically
    │
    ├─ Calls REST API
    │   └─ Gets JSON response
    │
    └─ Other systems integrate
        └─ Real-time processing
```

---

## Common Tasks

### Task 1: Upload a Complaint
```bash
curl -X POST http://localhost:5000/api/upload \
  -F "files=@complaint.json"
```

### Task 2: Get All Complaints
```bash
curl http://localhost:5000/api/complaints?limit=10
```

### Task 3: Export as JSON
```bash
curl http://localhost:5000/api/export/CMP-2025-00089/json > complaint.json
```

### Task 4: Export as CSV
```bash
curl http://localhost:5000/api/export/CMP-2025-00089/csv > complaint.csv
```

### Task 5: Search
```bash
curl http://localhost:5000/api/search?q=CMP-2025&type=complaint_id
```

---

## Default Configuration

File: `config.py`

Change these if needed:
```python
# Database
SQLALCHEMY_DATABASE_URI = 'sqlite:///audit.db'

# Debug mode
DEBUG = True  # Set to False for production

# Output directory
AUDIT_OUTPUT_DIR = 'outputs'
```

---

## Troubleshooting

### Problem: Port 5000 already in use
**Solution:** Change port in run_flask_server.py
```python
app.run(port=8000)  # Use 8000 instead
```

### Problem: CORS errors
**Solution:** Already configured in app/__init__.py
- Allows requests from localhost
- Add more origins if needed

### Problem: Database not found
**Solution:** Will be created automatically on first run
- Located at: `audit.db`

---

## Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run_flask_server:app
```

### Using Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "run_flask_server.py"]
```

Build and run:
```bash
docker build -t audit-logger .
docker run -p 5000:5000 audit-logger
```

---

## Next Steps

1. Start the Flask server
2. Open dashboard in browser
3. Upload complaint files
4. View audit trails
5. Integrate with your systems via REST API

---

**Flask integration complete! Your audit logger is now web-accessible.** 🎉
