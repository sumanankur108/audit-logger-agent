# 🚀 COMMAND REFERENCE - GET IT RUNNING NOW

## ⚡ THE FASTEST WAY (5 minutes)

### Command 1: Install
```bash
cd audit_logger_agent
pip install -r requirements.txt
```

### Command 2: Run It
```bash
python run_implementation.py
```

### Command 3: Check Output
```bash
ls outputs/
cat outputs/audit_trail_CMP-2025-00089.json
```

**DONE! You now have audit trails! 🎉**

---

## 📋 COMMON COMMANDS

### See Everything at Once
```bash
python run_implementation.py
```

### Run Full Example with Orchestrator
```bash
python integration_example.py
```

### Run Tests
```bash
python tests/test_audit_logger.py
```

### See Demo
```bash
python main.py
```

---

## 💻 PYTHON CODE SNIPPETS

### Snippet 1: Simplest Possible Code
```python
from src.autogen_agent import AutoGenAuditLoggerAgent

agent = AutoGenAuditLoggerAgent()
audit = agent.aggregate_workflow("CMP-2025-00089", outputs)
agent.export_audit_data("CMP-2025-00089")
```

### Snippet 2: With Error Handling
```python
from src.autogen_agent import AutoGenAuditLoggerAgent

agent = AutoGenAuditLoggerAgent()

for output in agent_outputs:
    result = agent.process_agent_output(
        output, output["agent_id"], output["workflow_step"]
    )
    print(f"Status: {result['status']}")

audit = agent.aggregate_workflow(complaint_id, agent_outputs)
print(f"Compliance: {audit['compliance_status']}")
```

### Snippet 3: Getting Different Reports
```python
from src.autogen_agent import AutoGenAuditLoggerAgent

agent = AutoGenAuditLoggerAgent()

# Process...
audit = agent.aggregate_workflow(complaint_id, outputs)

# Get reports
compliance = agent.get_compliance_report()
anomalies = agent.get_anomalies()
summary = agent.get_agent_summary()

print(f"Compliance: {compliance['overall_status']}")
print(f"Anomalies: {len(anomalies['missing_steps'])}")
print(f"Pass Rate: {summary['validation_pass_rate']:.2%}")
```

---

## 📂 WHAT GETS CREATED

After running `python run_implementation.py`:

```
outputs/
├── audit_trail_CMP-2025-00089.json    ← Complete audit trail
├── audit_index_CMP-2025-00089.csv     ← Spreadsheet-friendly index
└── [more complaints...]
```

---

## ✅ VERIFICATION CHECKLIST

- [ ] Run: `pip install -r requirements.txt`
- [ ] Run: `python run_implementation.py`
- [ ] Check: `outputs/` folder created
- [ ] Check: JSON file created
- [ ] Check: CSV file created
- [ ] Success! ✅

---

## 🔍 EXPECTED OUTPUT

When you run `python run_implementation.py`, you should see:

```
================================================================================
STEP 1: INITIALIZE AUDIT LOGGER AGENT
================================================================================
✓ Agent initialized: AuditLoggerAgent
✓ AutoGen available: False
✓ Output directory: outputs/

================================================================================
STEP 2: LOAD SAMPLE DATA
================================================================================
✓ Loaded: classification_output_01.json
✓ Loaded: evidence_packet_output_01.json
✓ Loaded: resolution_plan_output_01.json
✓ Loaded: credit_confirmation_output_01.json
✓ Loaded: resolution_message_output_01.json

✓ Total outputs loaded: 5

================================================================================
STEP 3: PROCESS INDIVIDUAL AGENT OUTPUTS
================================================================================

Processing: Complaint_Classifier (Agent: CLA-01)
  Status: success
  Validation: pass
  Compliance Flags: []

[... more processing ...]

================================================================================
STEP 4: AGGREGATE COMPLETE WORKFLOW
================================================================================
Aggregating workflow for complaint: CMP-2025-00089

✓ Workflow aggregated successfully
  Total entries: 5
  Steps completed: ['Complaint_Classifier', 'Evidence_Collector', 'Remedy_Planner', 'Credit_Trigger', 'Customer_Communicator']
  All steps completed: True
  Compliance status: pass

[... more reports ...]

================================================================================
✅ IMPLEMENTATION COMPLETE!
================================================================================
```

---

## 🎯 UNDERSTANDING THE OUTPUT

### JSON File Contains:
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
    }
    // ... more entries
  ]
}
```

### CSV File Contains:
```
workflow_step,agent_id,timestamp,status,complaint_id,customer_id
Complaint_Classifier,CLA-01,2025-11-28T17:06:56,classified,CMP-2025-00089,100034
Evidence_Collector,ECA-01,2025-11-28T17:06:56,evidence_ready,CMP-2025-00089,100034
```

---

## 🔧 CUSTOMIZATION

### Change Output Directory
```python
agent = AutoGenAuditLoggerAgent(output_dir="my_folder")
```

### Change Agent ID
```python
agent = AutoGenAuditLoggerAgent(agent_id="CustomAuditLogger")
```

### Change Config
Edit `config/audit_config.json` and restart

---

## ⚠️ TROUBLESHOOTING

### Issue: "ModuleNotFoundError"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "File not found"
**Solution:** Make sure you're in correct directory:
```bash
cd audit_logger_agent
```

### Issue: "No sample data"
**Solution:** Check files are in:
```
../audit-logger-agent-files/Inputs/
```

### Issue: "Permission denied"
**Solution:** Check write permissions to `outputs/` folder

---

## 🎓 LEARNING PATH

1. **First:** Read this file (2 min)
2. **Second:** Run `python run_implementation.py` (2 min)
3. **Third:** Check output files (2 min)
4. **Fourth:** Read QUICK_REFERENCE.md (5 min)
5. **Fifth:** Integrate with your code (varies)

---

## 📞 QUICK HELP

**Q: How do I run it?**
A: `python run_implementation.py`

**Q: Where are the outputs?**
A: In `outputs/` folder

**Q: What if it fails?**
A: Check troubleshooting section above

**Q: How do I integrate?**
A: See `integration_example.py` or IMPLEMENTATION_GUIDE.md

**Q: What gets generated?**
A: JSON audit trail + CSV index + compliance reports

---

## ✨ ONE-LINER QUICK START

```bash
cd audit_logger_agent && pip install -r requirements.txt && python run_implementation.py
```

**Copy, paste, run. Done! 🚀**

---

## 🎉 SUCCESS = Files Generated

You'll know it works when you see:
```
✅ outputs/audit_trail_CMP-2025-00089.json (exists)
✅ outputs/audit_index_CMP-2025-00089.csv (exists)
```

---

## 📖 WHERE TO GO NEXT

- **Need API details?** → QUICK_REFERENCE.md
- **Need integration help?** → IMPLEMENTATION_GUIDE.md  
- **Need everything?** → README.md
- **Need overview?** → PROJECT_SUMMARY.md

---

**Your audit logger is ready. Start with: `python run_implementation.py`**
