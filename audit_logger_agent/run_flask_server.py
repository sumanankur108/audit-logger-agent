"""
Run Flask Web Server for Audit Logger Agent

Usage:
    python run_flask_server.py
    
Then open browser to:
    http://localhost:5000
    
API endpoints:
    http://localhost:5000/api/

To use different config:
    export FLASK_ENV=production
    python run_flask_server.py
"""

import os
import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from app import create_app


def main():
    """Start Flask server"""
    
    # Get environment
    env = os.getenv('FLASK_ENV', 'development')
    
    # Create app
    app = create_app(env)
    
    # Print startup info
    print("\n" + "="*80)
    print("AUDIT LOGGER AGENT - FLASK WEB SERVER")
    print("="*80)
    print(f"\nEnvironment: {env}")
    print(f"Web Dashboard: http://localhost:5000")
    print(f"API Endpoints: http://localhost:5000/api/")
    print(f"Health Check: http://localhost:5000/health")
    
    print("\n" + "-"*80)
    print("Available Endpoints:")
    print("-"*80)
    
    print("\nWEB INTERFACE:")
    print("  GET  /                    - Dashboard")
    print("  GET  /audit/<complaint_id> - View audit trail")
    print("  GET  /search              - Search complaints")
    print("  GET  /reports             - View reports")
    
    print("\nREST API:")
    print("  GET  /api/health                    - Health check")
    print("  POST /api/process-complaint         - Process complaint")
    print("  GET  /api/audit-trail/<complaint_id> - Get audit trail")
    print("  GET  /api/complaints                - List complaints")
    print("  GET  /api/search                    - Search")
    print("  POST /api/upload                    - Upload files")
    print("  GET  /api/reports/compliance        - Compliance report")
    print("  GET  /api/export/<id>/<format>      - Export (json/csv)")
    
    print("\n" + "-"*80)
    print("Example Requests:")
    print("-"*80)
    
    print("\nList complaints:")
    print("  curl http://localhost:5000/api/complaints")
    
    print("\nProcess complaint:")
    print("  curl -X POST http://localhost:5000/api/process-complaint \\")
    print("    -H 'Content-Type: application/json' \\")
    print("    -d '{\"complaint_id\": \"CMP-123\", \"agent_id\": \"CLA-01\", ...}'")
    
    print("\nGet audit trail:")
    print("  curl http://localhost:5000/api/audit-trail/CMP-2025-00089")
    
    print("\nUpload files:")
    print("  curl -X POST http://localhost:5000/api/upload \\")
    print("    -F 'files=@complaint.json'")
    
    print("\nExport as JSON:")
    print("  curl http://localhost:5000/api/export/CMP-2025-00089/json")
    
    print("\nExport as CSV:")
    print("  curl http://localhost:5000/api/export/CMP-2025-00089/csv")
    
    print("\n" + "="*80)
    print("Server starting... Press CTRL+C to stop\n")
    print("="*80 + "\n")
    
    # Run server
    app.run(
        debug=(env == 'development'),
        host='0.0.0.0',
        port=5000,
        use_reloader=(env == 'development')
    )


if __name__ == '__main__':
    main()
