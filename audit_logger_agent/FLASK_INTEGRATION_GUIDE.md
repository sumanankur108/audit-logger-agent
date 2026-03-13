# 🌐 INTEGRATING FLASK INTO AUDIT LOGGER AGENT

## Why Flask? (Benefits)

Flask adds a **web interface** to your audit logger agent. Instead of just running Python scripts, you can:

- 📡 **Accept requests from other systems** (REST API)
- 🖥️ **View audit trails in a web dashboard**
- 🔍 **Search and filter complaints**
- 📊 **Generate reports visually**
- 📤 **Upload complaint files via web**
- 🔗 **Integrate with other applications**

---

## 💡 How Flask Helps

### Without Flask (Current)
```
Your System → Python Script → Outputs JSON/CSV
(Manual, limited integration)
```

### With Flask (Enhanced)
```
Web Browser  ──→
Mobile App   ──→  Flask Web Server → Audit Logger Agent → Database
Other System ──→
(Automated, seamless integration)
```

---

## 🎯 What We Can Build

### 1. **REST API Endpoints**
```
POST /api/process-complaint
  Input: 5 JSON files
  Output: Audit trail JSON
  
GET /api/audit-trail/<complaint_id>
  Returns: Complete audit record

GET /api/audit-index/<complaint_id>
  Returns: Summary CSV

POST /api/upload
  Upload complaint files
  
GET /api/reports
  Generate compliance reports
```

### 2. **Web Dashboard**
```
- View all complaints
- See audit trail for each complaint
- Search by complaint ID or customer
- Filter by status, date, priority
- View compliance reports
- Download JSON/CSV
```

### 3. **Admin Panel**
```
- Configure compliance rules
- Set up agent IDs
- View system statistics
- Monitor agent health
```

---

## 📁 NEW PROJECT STRUCTURE WITH FLASK

```
audit_logger_agent/
├── src/                          ← Core agent (unchanged)
│   ├── audit_logger.py
│   ├── validators.py
│   ├── compliance_checker.py
│   ├── report_generator.py
│   ├── autogen_agent.py
│   └── __init__.py
│
├── app/                          ← NEW: Flask application
│   ├── __init__.py              (App initialization)
│   ├── routes.py                (API endpoints)
│   ├── models.py                (Database models)
│   ├── services.py              (Business logic)
│   └── utils.py                 (Helper functions)
│
├── templates/                    ← NEW: HTML templates
│   ├── base.html                (Base template)
│   ├── dashboard.html           (Dashboard page)
│   ├── audit_trail.html         (Audit trail viewer)
│   ├── search.html              (Search page)
│   └── reports.html             (Reports page)
│
├── static/                       ← NEW: CSS/JavaScript
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── api/                          ← NEW: API handlers
│   ├── __init__.py
│   └── complaint_handler.py     (Handle complaints)
│
├── database/                     ← NEW: Database files
│   ├── __init__.py
│   └── db.py                    (Database config)
│
├── config.py                     ← NEW: Flask config
├── run_flask_server.py          ← NEW: Start Flask app
├── requirements.txt             ← UPDATED: Add Flask dependencies
│
├── tests/
│   ├── test_audit_logger.py    (Existing)
│   └── test_flask_api.py       ← NEW: API tests
│
├── outputs/                      ← Results folder
└── config/
    └── audit_config.json        ← Existing config
```

---

## 🛠️ HOW TO INTEGRATE FLASK

### Step 1: Install Dependencies

Add to `requirements.txt`:
```
flask==2.3.2
flask-restful==0.3.10
flask-cors==4.0.0
flask-sqlalchemy==3.0.5
flask-migrate==4.0.4
python-dotenv==1.0.0
```

Then run:
```bash
pip install -r requirements.txt
```

---

### Step 2: Create Flask App Structure

#### `app/__init__.py`
```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

db = SQLAlchemy()

def create_app(config_name='development'):
    """Create and configure Flask app"""
    app = Flask(__name__)
    
    # Load configuration
    if config_name == 'production':
        app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://...'
    else:
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///audit.db'
    
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Register blueprints (routes)
    from app.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
```

---

#### `app/routes.py` (REST API)
```python
from flask import Blueprint, request, jsonify
from src.autogen_agent import AutoGenAuditLoggerAgent

api_bp = Blueprint('api', __name__)

# Initialize agent
agent = AutoGenAuditLoggerAgent(
    agent_id="FlaskAuditAgent",
    output_dir="outputs"
)

@api_bp.route('/process-complaint', methods=['POST'])
def process_complaint():
    """Process a complaint through the agent"""
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Process through agent
        result = agent.process_agent_output(
            agent_output=data,
            source_agent=data.get('agent_id'),
            workflow_step=data.get('workflow_step')
        )
        
        return jsonify({
            'status': 'success',
            'result': result
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400


@api_bp.route('/audit-trail/<complaint_id>', methods=['GET'])
def get_audit_trail(complaint_id):
    """Get audit trail for a complaint"""
    try:
        # Read from database or file
        # TODO: Implement database queries
        return jsonify({
            'complaint_id': complaint_id,
            'audit_entries': [...]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 404


@api_bp.route('/upload', methods=['POST'])
def upload_files():
    """Upload complaint files"""
    try:
        files = request.files.getlist('files')
        
        # Process uploaded files
        results = []
        for file in files:
            data = file.read()
            # Process data
            results.append({'filename': file.filename, 'status': 'processed'})
        
        return jsonify({
            'status': 'success',
            'processed': len(results),
            'results': results
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@api_bp.route('/reports/<report_type>', methods=['GET'])
def get_report(report_type):
    """Generate reports"""
    try:
        # Generate report based on type
        if report_type == 'compliance':
            # Generate compliance report
            pass
        elif report_type == 'summary':
            # Generate summary report
            pass
        
        return jsonify({'report': '...'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400
```

---

#### `run_flask_server.py` (Start the app)
```python
"""
Run Flask Web Server for Audit Logger Agent

Usage:
    python run_flask_server.py
    
Then open: http://localhost:5000
"""

from app import create_app, db

if __name__ == '__main__':
    # Create Flask app
    app = create_app('development')
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # Run server
    print("="*80)
    print("AUDIT LOGGER AGENT - FLASK WEB SERVER")
    print("="*80)
    print("\n✓ Server starting...")
    print("✓ Open your browser to: http://localhost:5000")
    print("✓ API endpoints available at: http://localhost:5000/api")
    print("\nPress CTRL+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
```

---

#### `templates/dashboard.html` (Web Interface)
```html
<!DOCTYPE html>
<html>
<head>
    <title>Audit Logger Dashboard</title>
    <style>
        * { margin: 0; padding: 0; }
        body { font-family: Arial, sans-serif; background: #f5f5f5; }
        .container { max-width: 1200px; margin: 20px auto; padding: 20px; }
        .header { background: #2c3e50; color: white; padding: 20px; border-radius: 5px; }
        .card { background: white; padding: 20px; margin: 20px 0; border-radius: 5px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .button { background: #3498db; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
        .button:hover { background: #2980b9; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #ecf0f1; font-weight: bold; }
        .status-pass { color: green; font-weight: bold; }
        .status-fail { color: red; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 Audit Logger Dashboard</h1>
            <p>Monitor and manage complaint audit trails</p>
        </div>
        
        <div class="card">
            <h2>📊 Recent Complaints</h2>
            <table>
                <thead>
                    <tr>
                        <th>Complaint ID</th>
                        <th>Customer</th>
                        <th>Category</th>
                        <th>Status</th>
                        <th>Created</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody id="complaints-table">
                    <tr><td colspan="6">Loading...</td></tr>
                </tbody>
            </table>
        </div>
        
        <div class="card">
            <h2>📈 Statistics</h2>
            <p>Total Complaints: <strong id="total">0</strong></p>
            <p>Passed Validation: <strong id="passed">0</strong></p>
            <p>Compliance Issues: <strong id="issues">0</strong></p>
        </div>
    </div>
    
    <script>
        // Fetch complaints from API
        fetch('/api/complaints')
            .then(response => response.json())
            .then(data => {
                // Display complaints in table
                const tbody = document.getElementById('complaints-table');
                tbody.innerHTML = data.complaints.map(c => `
                    <tr>
                        <td>${c.complaint_id}</td>
                        <td>${c.customer_id}</td>
                        <td>${c.category}</td>
                        <td><span class="status-${c.status.toLowerCase()}">${c.status}</span></td>
                        <td>${c.created_at}</td>
                        <td><a href="/audit/${c.complaint_id}">View</a></td>
                    </tr>
                `).join('');
            });
    </script>
</body>
</html>
```

---

## 🚀 USAGE EXAMPLES

### Example 1: Process Complaint via API
```bash
curl -X POST http://localhost:5000/api/process-complaint \
  -H "Content-Type: application/json" \
  -d '{
    "complaint_id": "CMP-2025-00089",
    "category": "Delivery Delay",
    "agent_id": "CLA-01",
    "workflow_step": "Complaint_Classifier"
  }'
```

**Response:**
```json
{
  "status": "success",
  "result": {
    "complaint_id": "CMP-2025-00089",
    "validation_status": "pass",
    "compliance_check": "pass",
    "timestamp": "2025-11-28T17:06:56"
  }
}
```

---

### Example 2: Get Audit Trail
```bash
curl http://localhost:5000/api/audit-trail/CMP-2025-00089
```

**Response:**
```json
{
  "complaint_id": "CMP-2025-00089",
  "audit_entries": [
    {
      "workflow_step": "Complaint_Classifier",
      "timestamp": "2025-11-28T17:06:56",
      "status": "classified"
    },
    ...
  ]
}
```

---

### Example 3: Upload Files
```bash
curl -X POST http://localhost:5000/api/upload \
  -F "files=@classification.json" \
  -F "files=@evidence.json"
```

**Response:**
```json
{
  "status": "success",
  "processed": 2,
  "results": [...]
}
```

---

## 📊 BENEFITS VISUALIZATION

### Before Flask
```
┌─────────────┐
│ Python      │
│ Scripts     │
└──────┬──────┘
       │
       ├─ run_implementation.py
       ├─ main.py
       ├─ integration_example.py
       │
       └─ Outputs: JSON/CSV only
         (Limited access, manual process)
```

### After Flask
```
┌──────────────────────────────────────────────┐
│        Web Browser / Mobile App              │
│        Other Systems (via API)               │
└────────────────┬─────────────────────────────┘
                 │ HTTP/REST
┌────────────────▼─────────────────────────────┐
│     FLASK WEB SERVER (Port 5000)             │
│  ┌─────────────────────────────────────┐    │
│  │ /api/process-complaint              │    │
│  │ /api/audit-trail/<id>               │    │
│  │ /api/upload                         │    │
│  │ /api/reports                        │    │
│  │ /api/search                         │    │
│  │ /dashboard (Web UI)                 │    │
│  └─────────────────────────────────────┘    │
└────────────────┬─────────────────────────────┘
                 │
┌────────────────▼─────────────────────────────┐
│    AUDIT LOGGER AGENT                        │
│  (src/audit_logger.py)                       │
└────────────────┬─────────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
   ┌────▼────┐      ┌─────▼─────┐
   │ Database │      │ File Output│
   │(SQLite)  │      │(JSON/CSV)  │
   └──────────┘      └────────────┘
```

---

## 🔄 WORKFLOW WITH FLASK

```
USER/SYSTEM
    │
    ├─ Opens http://localhost:5000 (Web UI)
    │   └─ Sees dashboard, searches complaints
    │
    ├─ Uploads complaint files via /api/upload
    │   └─ Files processed, stored in database
    │
    ├─ Requests audit trail via /api/audit-trail/CMP-123
    │   └─ Gets JSON response immediately
    │
    ├─ Downloads report via /api/reports/compliance
    │   └─ Gets PDF or CSV report
    │
    └─ Other systems integrate via REST API
        └─ Real-time complaint processing
```

---

## 🎯 KEY FLASK FEATURES

| Feature | Purpose | Example |
|---------|---------|---------|
| **REST API** | Programmatic access | `POST /api/process-complaint` |
| **Web Dashboard** | Visual interface | View all complaints in browser |
| **File Upload** | Accept complaint files | `POST /api/upload` with files |
| **Search** | Find complaints | `GET /api/search?id=CMP-123` |
| **Reports** | Generate reports | `GET /api/reports/compliance` |
| **Database** | Store audit trails | SQLite or PostgreSQL |
| **Authentication** | Secure access | JWT tokens or API keys |
| **Logging** | Track API usage | Request/response logs |

---

## 💾 DATABASE SCHEMA

```sql
-- Complaints table
CREATE TABLE complaints (
    id INTEGER PRIMARY KEY,
    complaint_id VARCHAR UNIQUE,
    customer_id VARCHAR,
    category VARCHAR,
    priority VARCHAR,
    status VARCHAR,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- Audit entries table
CREATE TABLE audit_entries (
    id INTEGER PRIMARY KEY,
    complaint_id VARCHAR,
    workflow_step VARCHAR,
    agent_id VARCHAR,
    timestamp TIMESTAMP,
    validation_status VARCHAR,
    compliance_gdpr VARCHAR,
    compliance_sox VARCHAR,
    FOREIGN KEY (complaint_id) REFERENCES complaints(complaint_id)
);

-- Reports table
CREATE TABLE reports (
    id INTEGER PRIMARY KEY,
    complaint_id VARCHAR,
    report_type VARCHAR,
    content TEXT,
    generated_at TIMESTAMP,
    FOREIGN KEY (complaint_id) REFERENCES complaints(complaint_id)
);
```

---

## 🔐 SECURITY CONSIDERATIONS

```python
# 1. API Key Authentication
@api_bp.route('/process-complaint', methods=['POST'])
def process_complaint():
    api_key = request.headers.get('X-API-Key')
    if not validate_api_key(api_key):
        return {'error': 'Unauthorized'}, 401
    # Process complaint

# 2. CORS Protection
from flask_cors import CORS
CORS(app, resources={r"/api/*": {"origins": ["localhost", "yourdomain.com"]}})

# 3. Input Validation
from flask_restful import reqparse
parser = reqparse.RequestParser()
parser.add_argument('complaint_id', type=str, required=True)
args = parser.parse_args()

# 4. Rate Limiting
from flask_limiter import Limiter
limiter = Limiter(app, key_func=lambda: request.remote_addr)

@api_bp.route('/process-complaint', methods=['POST'])
@limiter.limit("10 per minute")
def process_complaint():
    pass
```

---

## 📈 SCALABILITY WITH FLASK

### Development
```bash
python run_flask_server.py
```

### Production
```bash
# Using Gunicorn (WSGI server)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Using Docker
docker build -t audit-logger .
docker run -p 5000:5000 audit-logger
```

---

## 🎯 INTEGRATION SCENARIOS

### Scenario 1: E-Commerce Platform
```
E-Commerce System
    │
    ├─ Customer complains on website
    ├─ System posts to /api/process-complaint
    ├─ Gets audit trail back
    ├─ Shows status to customer
    └─ Stores audit record in database
```

### Scenario 2: Support Portal
```
Customer Support Portal
    │
    ├─ Agent opens complaint
    ├─ Clicks "View Audit Trail"
    ├─ Dashboard shows /audit-trail/<id>
    ├─ Agent sees complete history
    └─ Can download as PDF/CSV
```

### Scenario 3: Enterprise Integration
```
Order Management System
    │ REST API
    ├─ Sends complaint data
    ├─ Audit Logger processes
    ├─ Returns audit trail
    ├─ Updates OMS database
    └─ Notifies customer
```

---

## ✨ SUMMARY: FLASK INTEGRATION BENEFITS

| Benefit | Impact |
|---------|--------|
| **Web Interface** | Non-technical users can use system |
| **REST API** | Other systems can integrate easily |
| **Real-time Processing** | Complaints processed instantly |
| **Database Storage** | Audit trails stored and searchable |
| **Dashboard** | Visual monitoring and reporting |
| **Scalability** | Handle many concurrent requests |
| **Security** | API keys, authentication, CORS |
| **Automation** | Eliminate manual processes |
| **Integration** | Connect with existing systems |
| **Reporting** | Generate compliance reports easily |

---

## 🚀 NEXT STEPS

1. **Add Flask to requirements.txt**
   ```bash
   pip install flask flask-restful flask-cors flask-sqlalchemy
   ```

2. **Create Flask app structure** (app/ folder)

3. **Define API endpoints** (routes.py)

4. **Create web dashboard** (templates/dashboard.html)

5. **Set up database** (database/db.py)

6. **Write API tests** (tests/test_flask_api.py)

7. **Run server**
   ```bash
   python run_flask_server.py
   ```

8. **Test API**
   ```bash
   curl http://localhost:5000/api/process-complaint -X POST
   ```

---

**Flask transforms your Audit Logger Agent from a command-line tool into an enterprise-ready web application!** 🌟
