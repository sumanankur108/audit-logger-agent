# Audit Logger Agent - Implementation Guide

## Quick Start

### 1. Installation

```bash
# Navigate to project directory
cd audit_logger_agent

# Install dependencies
pip install -r requirements.txt

# Optional: For full AutoGen capabilities
pip install pyautogen
```

### 2. Basic Example

```python
from src.autogen_agent import AutoGenAuditLoggerAgent

# Create agent instance
agent = AutoGenAuditLoggerAgent(
    agent_id="AuditLoggerAgent",
    output_dir="outputs"
)

# Process a complaint's workflow outputs
agent_outputs = [
    classification_output,  # From Classifier Agent
    evidence_output,        # From Evidence Collector Agent
    resolution_output,      # From Remedy Planner Agent
    credit_output,          # From Credit Trigger Agent
    message_output          # From Customer Communicator Agent
]

# Aggregate the complete audit trail
audit_trail = agent.aggregate_workflow(
    complaint_id="CMP-2025-00089",
    agent_outputs=agent_outputs
)

# Export the audit trail
files = agent.export_audit_data(
    complaint_id="CMP-2025-00089",
    format="both"  # Creates both JSON and CSV
)

print(f"Audit trail saved to: {files}")
```

### 3. Running Tests

```bash
# From project root
python tests/test_audit_logger.py

# This will:
# - Load sample data from audit-logger-agent-files/
# - Process each agent output
# - Aggregate complete workflow
# - Generate reports
# - Detect anomalies
# - Export audit data
```

### 4. Running Main Demo

```bash
python main.py

# This demonstrates:
# - Individual agent output processing
# - Workflow aggregation
# - Compliance report generation
# - Anomaly detection
# - Data export
# - Summary statistics
```

## Integration with Orchestration Agent

### In the Orchestrator

```python
from src.autogen_agent import AutoGenAuditLoggerAgent

class OrchestrationAgent:
    def __init__(self):
        self.audit_agent = AutoGenAuditLoggerAgent()
        self.all_outputs = []
    
    def execute_workflow(self, complaint):
        """Execute complaint resolution workflow"""
        
        # Step 1: Classify complaint
        classifier_output = self.classifier_agent.classify(complaint)
        self.all_outputs.append(classifier_output)
        
        # Log to audit agent
        self.audit_agent.process_agent_output(
            agent_output=classifier_output,
            source_agent="CLA-01",
            workflow_step="Complaint_Classifier"
        )
        
        # Step 2: Collect evidence
        evidence_output = self.evidence_agent.collect(complaint)
        self.all_outputs.append(evidence_output)
        
        self.audit_agent.process_agent_output(
            agent_output=evidence_output,
            source_agent="ECA-01",
            workflow_step="Evidence_Collector"
        )
        
        # Step 3: Plan remedy
        remedy_output = self.remedy_agent.plan(complaint, evidence_output)
        self.all_outputs.append(remedy_output)
        
        self.audit_agent.process_agent_output(
            agent_output=remedy_output,
            source_agent="RPA-01",
            workflow_step="Remedy_Planner"
        )
        
        # Step 4: Trigger credit
        credit_output = self.credit_agent.trigger(complaint, remedy_output)
        self.all_outputs.append(credit_output)
        
        self.audit_agent.process_agent_output(
            agent_output=credit_output,
            source_agent="CTA-01",
            workflow_step="Credit_Trigger"
        )
        
        # Step 5: Communicate with customer
        message_output = self.communicator_agent.send(complaint, credit_output)
        self.all_outputs.append(message_output)
        
        self.audit_agent.process_agent_output(
            agent_output=message_output,
            source_agent="COM-01",
            workflow_step="Customer_Communicator"
        )
        
        # Step 6: Generate final audit trail
        final_audit = self.audit_agent.aggregate_workflow(
            complaint_id=complaint.id,
            agent_outputs=self.all_outputs
        )
        
        # Export audit trail
        audit_files = self.audit_agent.export_audit_data(
            complaint_id=complaint.id,
            format="both"
        )
        
        # Return results
        return {
            "complaint_id": complaint.id,
            "status": "completed",
            "audit_trail": final_audit,
            "audit_files": audit_files
        }
```

## Agent Output Requirements

### What Each Agent Should Provide

#### Classifier Agent Output
```python
{
    "complaint_id": "CMP-2025-00089",
    "customer_id": "100034",
    "workflow_step": "Complaint_Classifier",
    "agent_id": "CLA-01",
    "timestamp": "2025-11-28T17:06:56Z",
    "status": "classified",
    "validation_status": "pass",
    # ... agent-specific fields
}
```

#### Evidence Collector Agent Output
```python
{
    "complaint_id": "CMP-2025-00089",
    "customer_id": "100034",
    "workflow_step": "Evidence_Collector",
    "agent_id": "ECA-01",
    "timestamp": "2025-11-28T17:06:56Z",
    "status": "evidence_ready",
    "validation_status": "pass",
    # ... agent-specific fields
}
```

#### Remedy Planner Agent Output
```python
{
    "complaint_id": "CMP-2025-00089",
    "customer_id": "100034",
    "workflow_step": "Remedy_Planner",
    "agent_id": "RPA-01",
    "timestamp": "2025-11-28T17:06:56Z",
    "status": "plan_ready",
    "validation_status": "pass",
    # ... agent-specific fields
}
```

#### Credit Trigger Agent Output
```python
{
    "complaint_id": "CMP-2025-00089",
    "customer_id": "100034",
    "workflow_step": "Credit_Trigger",
    "agent_id": "CTA-01",
    "timestamp": "2025-11-28T17:06:56Z",
    "status": "credit_approved",
    "validation_status": "pass",
    # ... agent-specific fields
}
```

#### Customer Communicator Agent Output
```python
{
    "complaint_id": "CMP-2025-00089",
    "customer_id": "100034",
    "workflow_step": "Customer_Communicator",
    "agent_id": "COM-01",
    "timestamp": "2025-11-28T17:06:56Z",
    "status": "message_sent",
    "validation_status": "pass",
    # ... agent-specific fields
}
```

## Compliance & Validation Features

### Automatic Validations

The agent automatically validates:

1. **Required Fields**
   - complaint_id (must start with "CMP-")
   - customer_id (SAP KNA1-KUNNR format)
   - timestamp (ISO 8601 format with timezone)
   - workflow_step (from predefined list)
   - agent_id (valid format: CLA-01, ECA-01, etc.)
   - status (from valid statuses list)

2. **Data Integrity**
   - Timestamp ordering
   - Complete workflow execution
   - No duplicate agent execution per step
   - Proper data types

3. **Compliance**
   - GDPR requirements (data minimization, transparency)
   - SOX requirements (accuracy, completeness, authorization)
   - Internal policy adherence

### Generating Compliance Reports

```python
# Get comprehensive compliance report
report = agent.get_compliance_report()

# Structure:
# {
#     "report_type": "compliance",
#     "total_entries": 5,
#     "valid_entries": 5,
#     "compliant_entries": 5,
#     "validation_rate": 1.0,
#     "compliance_rate": 1.0,
#     "total_complaints": 1,
#     "complaint_reports": { ... },
#     "overall_status": "pass"
# }

print(f"Validation Rate: {report['validation_rate']:.2%}")
print(f"Compliance Rate: {report['compliance_rate']:.2%}")
print(f"Overall Status: {report['overall_status']}")
```

## Anomaly Detection

### Built-in Anomaly Detection

The agent detects:

1. **Missing Workflow Steps**
   - Identifies complaints with incomplete workflows
   - Lists which required steps are missing

2. **Failed Validations**
   - Flags entries that failed validation
   - Documents validation errors

3. **Compliance Issues**
   - GDPR violations
   - SOX non-compliance
   - Policy violations

4. **Process Gaps**
   - Duplicate agent executions
   - Out-of-order timestamps
   - Incomplete evidence collection

### Accessing Anomalies

```python
anomalies = agent.get_anomalies()

# Structure:
# {
#     "missing_steps": [...],
#     "failed_validations": [...],
#     "compliance_issues": [...],
#     "timestamp_gaps": [...]
# }

for missing in anomalies["missing_steps"]:
    print(f"Complaint {missing['complaint_id']}: Missing {missing['missing_steps']}")

for violation in anomalies["failed_validations"]:
    print(f"Validation failed in {violation['workflow_step']}")
```

## Exception Handling

### Handling Validation Failures

```python
result = agent.process_agent_output(output, step, agent_id)

if result["status"] != "success":
    error_msg = result.get("error")
    logger.error(f"Processing failed: {error_msg}")
    
    # Implement retry logic or manual review
    if "Missing required field" in error_msg:
        # Request missing data from source agent
        pass
    elif "Invalid format" in error_msg:
        # Route to data correction queue
        pass
    else:
        # Escalate for manual review
        pass
```

### Accessing Exception Logs

```python
# Access raw exceptions from audit logger
exceptions = agent.audit_logger.exceptions

for exc in exceptions:
    print(f"Exception in {exc['workflow_step']}:")
    print(f"  Complaint: {exc['complaint_id']}")
    print(f"  Error: {exc['error']}")
    print(f"  Timestamp: {exc['timestamp']}")
```

## Output Files

### Generated Files

After processing a complaint:

1. **Audit Trail (JSON)**
   - File: `audit_trail_{complaint_id}.json`
   - Contains complete audit entries with all details
   - Machine-readable format

2. **Audit Index (CSV)**
   - File: `audit_index_{complaint_id}.csv`
   - Contains summary rows for each step
   - Human-readable format
   - Spreadsheet-friendly

### File Location

```
outputs/
├── audit_trail_CMP-2025-00089.json
├── audit_index_CMP-2025-00089.csv
├── audit_trail_CMP-2025-00090.json
├── audit_index_CMP-2025-00090.csv
└── ...
```

## Configuration

### Audit Configuration (`config/audit_config.json`)

Key configuration options:

```json
{
  "compliance_rules": {
    "require_all_steps": true,
    "max_step_duration_minutes": 30,
    "require_validation": true,
    "require_timestamp": true,
    "require_complete_audit_trail": true
  },
  "workflow_steps": [
    "Complaint_Classifier",
    "Evidence_Collector",
    "Remedy_Planner",
    "Credit_Trigger",
    "Customer_Communicator",
    "Audit_Logger"
  ]
}
```

### Customization

Modify config to:
- Change max step duration
- Add/remove workflow steps
- Adjust compliance requirements
- Modify output formats

## Performance Tips

1. **Batch Processing**
   ```python
   # Process multiple complaints efficiently
   for complaint_batch in complaint_batches:
       for complaint in complaint_batch:
           agent.aggregate_workflow(
               complaint.id,
               complaint.all_outputs
           )
   ```

2. **Asynchronous Processing**
   ```python
   # For high-volume scenarios
   import asyncio
   
   async def process_complaint(agent, complaint):
       return agent.aggregate_workflow(...)
   
   tasks = [process_complaint(agent, c) for c in complaints]
   results = await asyncio.gather(*tasks)
   ```

3. **Memory Management**
   ```python
   # Clear old logs periodically
   agent.audit_logger.audit_logs.clear()
   agent.audit_logger.exceptions.clear()
   ```

## Monitoring & Maintenance

### Tracking Agent Health

```python
summary = agent.get_agent_summary()

print(f"Total Logs: {summary['total_logs_processed']}")
print(f"Exceptions: {summary['total_exceptions']}")
print(f"Pass Rate: {summary['validation_pass_rate']:.2%}")
print(f"Compliance: {summary['compliance_status']}")

# Alert if pass rate drops below threshold
if summary['validation_pass_rate'] < 0.95:
    logger.warning("Validation pass rate below 95%")
```

### Regular Audits

```python
# Generate weekly compliance report
weekly_report = agent.get_compliance_report()

# Generate anomaly report
anomaly_report = agent.audit_logger.report_generator.generate_anomaly_report(
    agent.audit_logger.audit_logs
)

# Archive old logs
import shutil
shutil.make_archive("audit_archive_2025_w01", "zip", "outputs")
```

## Troubleshooting Guide

### Issue: "Missing required field"

**Cause**: Agent output missing complaint_id, customer_id, or timestamp

**Solution**:
1. Verify all agent outputs include required fields
2. Check field names match exactly
3. Ensure timestamp is ISO 8601 format

```python
# Validate before processing
required_fields = ["complaint_id", "customer_id", "timestamp", "workflow_step", "agent_id"]
for field in required_fields:
    if field not in output:
        raise ValueError(f"Missing required field: {field}")
```

### Issue: "Invalid workflow_step"

**Cause**: Workflow step not in predefined list

**Solution**:
1. Check valid workflow steps in config
2. Update config if adding new steps
3. Ensure agent sets correct workflow_step

```python
valid_steps = agent.audit_logger.config["workflow_steps"]
if output["workflow_step"] not in valid_steps:
    raise ValueError(f"Invalid step: {output['workflow_step']}")
```

### Issue: Validation failures with no clear reason

**Solution**:
1. Check agent output structure against examples
2. Review audit logs for detailed error messages
3. Enable debug logging

```python
import logging
logging.basicConfig(level=logging.DEBUG)
# Now runs with detailed debug output
```

## Best Practices

1. **Always Process Outputs in Sequence**
   - Process outputs in the order they're generated
   - This ensures timestamp ordering is correct

2. **Include Complete Agent Details**
   - Provide all agent-specific fields in output
   - Include validation_status from the agent
   - Document any decisions or exceptions

3. **Handle Exceptions Early**
   - Don't ignore validation failures
   - Document exceptions with full context
   - Route for manual review if needed

4. **Regular Compliance Audits**
   - Generate reports weekly
   - Review anomalies promptly
   - Archive audit trails securely

5. **Monitor Agent Health**
   - Track validation pass rates
   - Monitor compliance violations
   - Alert on anomalies

---

For more detailed information, see README.md
