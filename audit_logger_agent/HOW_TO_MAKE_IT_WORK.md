# HOW TO MAKE IT WORK - STEP-BY-STEP GUIDE

## 🚀 Quick Start (5 Minutes)

### Step 1: Install Dependencies (30 seconds)
```bash
cd audit_logger_agent
pip install -r requirements.txt
```

### Step 2: Run the Implementation Script (2 minutes)
```bash
python run_implementation.py
```

**What happens:**
- Loads your sample data from `../audit-logger-agent-files/Inputs/`
- Processes each agent output
- Validates and checks compliance
- Generates audit trail
- Exports to JSON and CSV
- Shows you the results

### Step 3: Check the Output (1 minute)
```bash
# Look in the 'outputs' folder:
ls outputs/
```

You'll see:
- `audit_trail_CMP-2025-00089.json` - Complete audit trail
- `audit_index_CMP-2025-00089.csv` - Excel-friendly index

**Done! That's it! 🎉**

---

## 📝 If You Want to Integrate with Your Code

### Option 1: Simple Integration (Copy-Paste)

```python
from src.autogen_agent import AutoGenAuditLoggerAgent

# Create agent
agent = AutoGenAuditLoggerAgent()

# Process each agent output
agent.process_agent_output(output, agent_id, workflow_step)

# Get final audit trail
audit_trail = agent.aggregate_workflow(complaint_id, all_outputs)

# Export results
files = agent.export_audit_data(complaint_id, format="both")
```

### Option 2: Full Orchestration Example

```bash
python integration_example.py
```

This shows complete integration with an orchestrator.

---

## 🔍 Understanding the Output

### What Gets Generated

**1. Audit Trail (JSON)**
```json
{
  "audit": [
    {
      "workflow_step": "Complaint_Classifier",
      "agent_id": "CLA-01",
      "timestamp": "2025-11-28T17:06:56Z",
      "status": "classified",
      "complaint_id": "CMP-2025-00089",
      "customer_id": "100034",
      "validation_status": "pass",
      "compliance_flags": []
    },
    // ... more entries
  ],
  "generated_by": "ALA-01",
  "generated_at": "2025-11-28T17:07:00Z",
  "total_entries": 5
}
```

**2. Audit Index (CSV)**
```csv
workflow_step,agent_id,timestamp,status,complaint_id,customer_id,validation_status
Complaint_Classifier,CLA-01,2025-11-28T17:06:56,classified,CMP-2025-00089,100034,pass
Evidence_Collector,ECA-01,2025-11-28T17:06:56,evidence_ready,CMP-2025-00089,100034,pass
Remedy_Planner,RPA-01,2025-11-28T17:06:56,plan_ready,CMP-2025-00089,100034,pass
Credit_Trigger,CTA-01,2025-11-28T17:06:56,credit_approved,CMP-2025-00089,100034,pass
Customer_Communicator,COM-01,2025-11-28T17:06:56,message_sent,CMP-2025-00089,100034,pass
```

---

## ✅ Validation & Compliance Output

The agent automatically validates and reports:

**Validation Checks:**
- ✓ All required fields present
- ✓ Correct data types
- ✓ Valid timestamps (ISO 8601)
- ✓ Valid agent IDs
- ✓ Proper workflow steps

**Compliance Checks:**
- ✓ GDPR compliance
- ✓ SOX audit trail requirements
- ✓ Data integrity
- ✓ Complete workflow execution

---

## 🎯 Example 1: Minimal Code (3 lines)

```python
from src.autogen_agent import AutoGenAuditLoggerAgent

agent = AutoGenAuditLoggerAgent()
audit_trail = agent.aggregate_workflow("CMP-2025-00089", agent_outputs)
print(audit_trail)
```

---

## 🎯 Example 2: Complete Implementation

```python
import json
from pathlib import Path
from src.autogen_agent import AutoGenAuditLoggerAgent

# Initialize
agent = AutoGenAuditLoggerAgent(output_dir="my_outputs")

# Load your data
agent_outputs = []
for file in Path("data").glob("*.json"):
    with open(file) as f:
        agent_outputs.append(json.load(f))

# Process
complaint_id = "CMP-2025-00089"
audit_trail = agent.aggregate_workflow(complaint_id, agent_outputs)

# Get reports
compliance = agent.get_compliance_report()
anomalies = agent.get_anomalies()

# Export
files = agent.export_audit_data(complaint_id, format="both")

# Results
print(f"Audit trail: {files['json_file']}")
print(f"Index: {files['csv_file']}")
print(f"Compliance: {compliance['overall_status']}")
```

---

## 🎯 Example 3: With Error Handling

```python
from src.autogen_agent import AutoGenAuditLoggerAgent

agent = AutoGenAuditLoggerAgent()

try:
    # Process each output
    for output in agent_outputs:
        result = agent.process_agent_output(
            agent_output=output,
            source_agent=output["agent_id"],
            workflow_step=output["workflow_step"]
        )
        
        if result["status"] != "success":
            print(f"⚠ Issue: {result.get('error')}")
            continue
        
        print(f"✓ Processed {output['agent_id']}")
    
    # Aggregate
    audit_trail = agent.aggregate_workflow(complaint_id, agent_outputs)
    
    # Export
    agent.export_audit_data(complaint_id)
    
except Exception as e:
    print(f"Error: {e}")
```

---

## 📊 Getting Specific Outputs

### Compliance Report
```python
report = agent.get_compliance_report()
print(f"Compliance Rate: {report['compliance_rate']:.2%}")
print(f"Status: {report['overall_status']}")
```

### Anomalies
```python
anomalies = agent.get_anomalies()
print(f"Missing steps: {anomalies['missing_steps']}")
print(f"Failed validations: {anomalies['failed_validations']}")
```

### Summary Stats
```python
summary = agent.get_agent_summary()
print(f"Total logs: {summary['total_logs_processed']}")
print(f"Validation rate: {summary['validation_pass_rate']:.2%}")
```

---

## 🔄 Processing Workflow

```
Your Agent Outputs (JSON)
          ↓
    [Audit Logger Agent]
          ↓
    Step 1: Validate
    - Check required fields
    - Verify formats
    - Check data types
          ↓
    Step 2: Aggregate
    - Combine all outputs
    - Maintain order
    - Link relationships
          ↓
    Step 3: Check Compliance
    - GDPR validation
    - SOX requirements
    - Policy enforcement
          ↓
    Step 4: Generate Reports
    - JSON audit trail
    - CSV index
    - Compliance report
          ↓
    Step 5: Detect Anomalies
    - Missing steps
    - Validation failures
    - Compliance violations
          ↓
    Step 6: Export Results
    - Save to files
    - Format output
    - Return results
          ↓
    Final Output Files
    - audit_trail_CMP-2025-00089.json
    - audit_index_CMP-2025-00089.csv
```

---

## ✨ What You Get

✅ Complete audit trail of complaint resolution
✅ GDPR & SOX compliance validation
✅ Anomaly detection and alerting
✅ Multiple export formats (JSON, CSV)
✅ Real-time compliance reporting
✅ Exception logging and tracking
✅ Performance metrics

---

## 🚀 Next Steps

1. **Run the script:** `python run_implementation.py`
2. **Check outputs:** Open the generated JSON and CSV files
3. **Review compliance:** Look at compliance report
4. **Integrate:** Use integration_example.py as template
5. **Customize:** Modify config/audit_config.json as needed

---

## 📞 Quick Troubleshooting

### "Module not found error"
```bash
cd audit_logger_agent
pip install -r requirements.txt
```

### "File not found error"
Make sure sample data is in:
```
../audit-logger-agent-files/Inputs/
```

### "No output files generated"
Check the `outputs/` directory was created

### "Validation failures"
Review QUICK_REFERENCE.md for valid field formats

---

## 🎓 That's It!

You now know:
1. ✅ How to run the agent
2. ✅ How to process outputs
3. ✅ How to get results
4. ✅ How to integrate it
5. ✅ How to troubleshoot

**Start with: `python run_implementation.py`**

**Questions? Check: QUICK_REFERENCE.md or IMPLEMENTATION_GUIDE.md**
