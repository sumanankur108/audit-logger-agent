"""
Flask Routes (API and Web)
Place this in: app/routes.py
"""

from flask import Blueprint, request, jsonify, render_template, send_file
import json
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Create blueprints first (avoid circular imports)
api_bp = Blueprint('api', __name__)
web_bp = Blueprint('web', __name__)

# Initialize components lazily
agent = None
validator = None
compliance_checker = None

def get_agent():
    """Lazy load agent to avoid circular imports"""
    global agent
    if agent is None:
        from src.autogen_agent import AutoGenAuditLoggerAgent
        agent = AutoGenAuditLoggerAgent(
            agent_id="FlaskAuditAgent",
            output_dir="outputs"
        )
    return agent

def get_validator():
    """Lazy load validator to avoid circular imports"""
    global validator
    if validator is None:
        from src.validators import AuditLogValidator
        validator = AuditLogValidator()
    return validator

def get_compliance_checker():
    """Lazy load compliance checker to avoid circular imports"""
    global compliance_checker
    if compliance_checker is None:
        from src.compliance_checker import ComplianceChecker
        compliance_checker = ComplianceChecker()
    return compliance_checker

# Store processed complaints in memory (in production, use database)
complaints_cache = {}


# ============================================================================
# WEB ROUTES (Dashboard and UI)
# ============================================================================

@web_bp.route('/')
def dashboard():
    """Main dashboard page"""
    return render_template('dashboard.html', complaints=complaints_cache)


@web_bp.route('/audit/<complaint_id>')
def view_audit_trail(complaint_id):
    """View specific audit trail"""
    if complaint_id not in complaints_cache:
        return render_template('404.html', message='Complaint not found'), 404
    
    complaint = complaints_cache[complaint_id]
    return render_template('audit_trail.html', complaint=complaint)


@web_bp.route('/search')
def search():
    """Search page"""
    return render_template('search.html')


@web_bp.route('/reports')
def reports():
    """Reports page"""
    return render_template('reports.html')


# ============================================================================
# API ROUTES (REST Endpoints)
# ============================================================================

@api_bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'operational',
        'service': 'Audit Logger Agent',
        'version': '1.0.0'
    }), 200


@api_bp.route('/process-complaint', methods=['POST'])
def process_complaint():
    """
    Process a single complaint through the audit logger
    
    Expected JSON:
    {
        "complaint_id": "CMP-2025-00089",
        "agent_id": "CLA-01",
        "workflow_step": "Complaint_Classifier",
        ...
    }
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        # Get lazy-loaded instances
        agent = get_agent()
        validator = get_validator()
        compliance = get_compliance_checker()
        
        # Validate input
        validation_result = validator.validate_entry(data)
        if not validation_result['valid']:
            return jsonify({
                'error': 'Validation failed',
                'issues': validation_result['issues']
            }), 400
        
        # Check compliance
        compliance_result = compliance.check_entry(data)
        
        # Process through agent
        result = agent.process_agent_output(
            agent_output=data,
            source_agent=data.get('agent_id'),
            workflow_step=data.get('workflow_step')
        )
        
        # Store in cache
        complaint_id = data.get('complaint_id')
        if complaint_id not in complaints_cache:
            complaints_cache[complaint_id] = {
                'complaint_id': complaint_id,
                'entries': [],
                'compliance': compliance_result
            }
        
        complaints_cache[complaint_id]['entries'].append(result)
        
        return jsonify({
            'status': 'success',
            'complaint_id': complaint_id,
            'result': result,
            'compliance': compliance_result
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@api_bp.route('/audit-trail/<complaint_id>', methods=['GET'])
def get_audit_trail(complaint_id):
    """
    Get complete audit trail for a complaint
    
    URL: /api/audit-trail/CMP-2025-00089
    """
    try:
        if complaint_id not in complaints_cache:
            return jsonify({
                'error': 'Complaint not found',
                'complaint_id': complaint_id
            }), 404
        
        complaint = complaints_cache[complaint_id]
        
        return jsonify({
            'status': 'success',
            'complaint_id': complaint_id,
            'total_entries': len(complaint['entries']),
            'entries': complaint['entries'],
            'compliance': complaint.get('compliance', {})
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@api_bp.route('/upload', methods=['POST'])
def upload_files():
    """
    Upload complaint JSON files
    
    Expected: multipart/form-data with JSON files
    """
    try:
        files = request.files.getlist('files')
        
        if not files:
            return jsonify({'error': 'No files provided'}), 400
        
        agent = get_agent()
        
        results = []
        processed_count = 0
        
        for file in files:
            try:
                # Read and parse JSON
                data = json.loads(file.read().decode('utf-8'))
                
                # Process the file
                result = agent.process_agent_output(
                    agent_output=data,
                    source_agent=data.get('agent_id'),
                    workflow_step=data.get('workflow_step')
                )
                
                # Store result
                complaint_id = data.get('complaint_id')
                if complaint_id not in complaints_cache:
                    complaints_cache[complaint_id] = {
                        'complaint_id': complaint_id,
                        'entries': []
                    }
                
                complaints_cache[complaint_id]['entries'].append(result)
                processed_count += 1
                
                results.append({
                    'filename': file.filename,
                    'status': 'success',
                    'complaint_id': complaint_id
                })
                
            except json.JSONDecodeError:
                results.append({
                    'filename': file.filename,
                    'status': 'error',
                    'error': 'Invalid JSON'
                })
            except Exception as e:
                results.append({
                    'filename': file.filename,
                    'status': 'error',
                    'error': str(e)
                })
        
        return jsonify({
            'status': 'success',
            'total_files': len(files),
            'processed': processed_count,
            'results': results
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@api_bp.route('/complaints', methods=['GET'])
def list_complaints():
    """
    List all complaints
    
    Query params:
        - limit: Number of results (default: 50)
        - offset: Offset for pagination (default: 0)
        - status: Filter by status
    """
    try:
        limit = request.args.get('limit', 50, type=int)
        offset = request.args.get('offset', 0, type=int)
        
        complaints = []
        for complaint_id, complaint_data in list(complaints_cache.items())[offset:offset+limit]:
            complaints.append({
                'complaint_id': complaint_id,
                'entry_count': len(complaint_data['entries']),
                'created_at': complaint_data['entries'][0].get('timestamp') if complaint_data['entries'] else None
            })
        
        return jsonify({
            'status': 'success',
            'total': len(complaints_cache),
            'returned': len(complaints),
            'complaints': complaints
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@api_bp.route('/search', methods=['GET'])
def search_complaints():
    """
    Search complaints
    
    Query params:
        - q: Search query (complaint_id or customer_id)
        - type: Search type (complaint_id, customer_id, category)
    """
    try:
        query = request.args.get('q', '')
        search_type = request.args.get('type', 'complaint_id')
        
        if not query:
            return jsonify({'error': 'Search query required'}), 400
        
        results = []
        
        for complaint_id, complaint_data in complaints_cache.items():
            if search_type == 'complaint_id' and query.lower() in complaint_id.lower():
                results.append({
                    'complaint_id': complaint_id,
                    'entries': len(complaint_data['entries'])
                })
        
        return jsonify({
            'status': 'success',
            'query': query,
            'type': search_type,
            'results': results
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@api_bp.route('/reports/compliance', methods=['GET'])
def get_compliance_report():
    """
    Generate compliance report
    
    Query params:
        - complaint_id: Specific complaint (optional)
    """
    try:
        complaint_id = request.args.get('complaint_id')
        
        report = {
            'title': 'Compliance Report',
            'generated_at': None,
            'checks': {
                'gdpr': {'passed': 0, 'failed': 0},
                'sox': {'passed': 0, 'failed': 0},
                'total': 0
            }
        }
        
        # Analyze complaints
        for cid, complaint_data in complaints_cache.items():
            if complaint_id and cid != complaint_id:
                continue
            
            for entry in complaint_data['entries']:
                report['checks']['total'] += 1
                # Count compliance results
        
        return jsonify({
            'status': 'success',
            'report': report
        }), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@api_bp.route('/export/<complaint_id>/<format>', methods=['GET'])
def export_audit_trail(complaint_id, format):
    """
    Export audit trail
    
    Formats: json, csv
    """
    try:
        if complaint_id not in complaints_cache:
            return jsonify({'error': 'Complaint not found'}), 404
        
        complaint = complaints_cache[complaint_id]
        
        if format == 'json':
            return jsonify(complaint), 200
        
        elif format == 'csv':
            # Convert to CSV format
            csv_data = 'Workflow_Step,Agent_ID,Timestamp,Status\n'
            for entry in complaint['entries']:
                csv_data += f"{entry.get('workflow_step')},{entry.get('agent_id')},{entry.get('timestamp')},{entry.get('status')}\n"
            
            return csv_data, 200, {'Content-Type': 'text/csv', 'Content-Disposition': f'attachment; filename={complaint_id}.csv'}
        
        else:
            return jsonify({'error': 'Invalid format'}), 400
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@api_bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@api_bp.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500
