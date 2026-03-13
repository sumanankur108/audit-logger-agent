"""
Complete Implementation Guide - Get Audit Logger Agent Working

This script shows you step-by-step how to:
1. Initialize the agent
2. Load sample data
3. Process agent outputs
4. Generate audit trails
5. Export results

Just run this script and you'll see everything working!
"""

import json
import sys
from pathlib import Path

# Step 1: Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from src.autogen_agent import AutoGenAuditLoggerAgent


def step_1_initialize():
    """Step 1: Initialize the Audit Logger Agent"""
    print("\n" + "="*80)
    print("STEP 1: INITIALIZE AUDIT LOGGER AGENT")
    print("="*80)
    
    agent = AutoGenAuditLoggerAgent(
        agent_id="AuditLoggerAgent",
        output_dir="outputs"
    )
    
    print(f"✓ Agent initialized: {agent.agent_id}")
    print(f"✓ AutoGen available: {agent.autogen_available}")
    print(f"✓ Output directory: outputs/")
    
    return agent


def step_2_load_sample_data():
    """Step 2: Load sample data from uploaded files"""
    print("\n" + "="*80)
    print("STEP 2: LOAD SAMPLE DATA")
    print("="*80)
    
    data_dir = Path("../audit-logger-agent-files/Inputs")
    agent_outputs = []
    
    input_files = [
        "classification_output_01.json",
        "evidence_packet_output_01.json",
        "resolution_plan_output_01.json",
        "credit_confirmation_output_01.json",
        "resolution_message_output_01.json"
    ]
    
    for filename in input_files:
        file_path = data_dir / filename
        if file_path.exists():
            with open(file_path, 'r') as f:
                data = json.load(f)
                agent_outputs.append(data)
                print(f"✓ Loaded: {filename}")
        else:
            print(f"⚠ File not found: {file_path}")
    
    print(f"\n✓ Total outputs loaded: {len(agent_outputs)}")
    return agent_outputs


def step_3_process_individual_outputs(agent, agent_outputs):
    """Step 3: Process each agent output individually"""
    print("\n" + "="*80)
    print("STEP 3: PROCESS INDIVIDUAL AGENT OUTPUTS")
    print("="*80)
    
    results = []
    for output in agent_outputs:
        workflow_step = output.get("workflow_step", "Unknown")
        agent_id = output.get("agent_id", "Unknown")
        
        print(f"\nProcessing: {workflow_step} (Agent: {agent_id})")
        
        result = agent.process_agent_output(
            agent_output=output,
            source_agent=agent_id,
            workflow_step=workflow_step
        )
        
        print(f"  Status: {result.get('status')}")
        print(f"  Validation: {result.get('validation_status')}")
        print(f"  Compliance Flags: {result.get('compliance_flags', [])}")
        
        results.append(result)
    
    return results


def step_4_aggregate_workflow(agent, agent_outputs):
    """Step 4: Aggregate complete workflow"""
    print("\n" + "="*80)
    print("STEP 4: AGGREGATE COMPLETE WORKFLOW")
    print("="*80)
    
    complaint_id = agent_outputs[0].get("complaint_id", "CMP-2025-00089")
    
    print(f"Aggregating workflow for complaint: {complaint_id}")
    
    audit_trail = agent.aggregate_workflow(
        complaint_id=complaint_id,
        agent_outputs=agent_outputs
    )
    
    print(f"\n✓ Workflow aggregated successfully")
    print(f"  Total entries: {audit_trail['summary'].get('total_steps')}")
    print(f"  Steps completed: {audit_trail['summary'].get('steps_completed')}")
    print(f"  All steps completed: {audit_trail['summary'].get('all_steps_completed')}")
    print(f"  Compliance status: {audit_trail.get('compliance_status')}")
    
    return complaint_id, audit_trail


def step_5_generate_reports(agent):
    """Step 5: Generate compliance and anomaly reports"""
    print("\n" + "="*80)
    print("STEP 5: GENERATE REPORTS")
    print("="*80)
    
    # Compliance Report
    print("\n📊 COMPLIANCE REPORT")
    compliance_report = agent.get_compliance_report()
    print(f"  Total entries: {compliance_report.get('total_entries')}")
    print(f"  Valid entries: {compliance_report.get('valid_entries')}")
    print(f"  Compliance rate: {compliance_report.get('compliance_rate'):.2%}")
    print(f"  Overall status: {compliance_report.get('overall_status')}")
    
    # Anomalies
    print("\n⚠️  ANOMALY DETECTION")
    anomalies = agent.get_anomalies()
    print(f"  Missing steps: {len(anomalies.get('missing_steps', []))}")
    print(f"  Failed validations: {len(anomalies.get('failed_validations', []))}")
    print(f"  Compliance issues: {len(anomalies.get('compliance_issues', []))}")
    
    # Agent Summary
    print("\n📈 AGENT SUMMARY")
    summary = agent.get_agent_summary()
    print(f"  Total logs processed: {summary.get('total_logs_processed')}")
    print(f"  Total exceptions: {summary.get('total_exceptions')}")
    print(f"  Unique complaints: {summary.get('unique_complaints')}")
    print(f"  Unique customers: {summary.get('unique_customers')}")
    print(f"  Validation pass rate: {summary.get('validation_pass_rate'):.2%}")
    print(f"  Compliance status: {summary.get('compliance_status')}")
    
    return compliance_report, anomalies, summary


def step_6_export_data(agent, complaint_id):
    """Step 6: Export audit trail to files"""
    print("\n" + "="*80)
    print("STEP 6: EXPORT AUDIT TRAIL")
    print("="*80)
    
    files = agent.export_audit_data(
        complaint_id=complaint_id,
        format="both"
    )
    
    print(f"\n✓ Export successful:")
    for file_type, file_path in files.items():
        if file_path:
            print(f"  {file_type}: {file_path}")
            
            # Show file was created
            file = Path(file_path)
            if file.exists():
                size = file.stat().st_size
                print(f"    ✓ File created ({size:,} bytes)")
    
    return files


def step_7_view_outputs(complaint_id):
    """Step 7: View the generated output files"""
    print("\n" + "="*80)
    print("STEP 7: VIEW GENERATED FILES")
    print("="*80)
    
    json_file = Path(f"outputs/audit_trail_{complaint_id}.json")
    csv_file = Path(f"outputs/audit_index_{complaint_id}.csv")
    
    # Show JSON preview
    if json_file.exists():
        print(f"\n📄 JSON Audit Trail Preview ({json_file.name}):")
        with open(json_file, 'r') as f:
            data = json.load(f)
            print(f"  Total audit entries: {data.get('total_entries')}")
            print(f"  Generated by: {data.get('generated_by')}")
            print(f"  Generated at: {data.get('generated_at')}")
            
            # Show sample entry
            if data.get('audit'):
                first_entry = data['audit'][0]
                print(f"\n  Sample Entry (First):")
                print(f"    Workflow Step: {first_entry.get('workflow_step')}")
                print(f"    Agent ID: {first_entry.get('agent_id')}")
                print(f"    Status: {first_entry.get('status')}")
                print(f"    Timestamp: {first_entry.get('timestamp')}")
    
    # Show CSV preview
    if csv_file.exists():
        print(f"\n📋 CSV Audit Index Preview ({csv_file.name}):")
        with open(csv_file, 'r') as f:
            lines = f.readlines()
            print(f"  Total rows: {len(lines) - 1}")  # Exclude header
            print(f"  Header: {lines[0].strip()}")
            if len(lines) > 1:
                print(f"  First row: {lines[1].strip()}")


def main():
    """Run complete implementation"""
    print("\n" + "🚀 "*40)
    print("AUDIT LOGGER AGENT - COMPLETE IMPLEMENTATION")
    print("🚀 "*40)
    
    try:
        # Step 1: Initialize
        agent = step_1_initialize()
        
        # Step 2: Load data
        agent_outputs = step_2_load_sample_data()
        
        if not agent_outputs:
            print("\n❌ No sample data found. Make sure sample files are in:")
            print("   ../audit-logger-agent-files/Inputs/")
            return
        
        # Step 3: Process individual outputs
        step_3_process_individual_outputs(agent, agent_outputs)
        
        # Step 4: Aggregate workflow
        complaint_id, audit_trail = step_4_aggregate_workflow(agent, agent_outputs)
        
        # Step 5: Generate reports
        step_5_generate_reports(agent)
        
        # Step 6: Export data
        step_6_export_data(agent, complaint_id)
        
        # Step 7: View outputs
        step_7_view_outputs(complaint_id)
        
        # Final summary
        print("\n" + "="*80)
        print("✅ IMPLEMENTATION COMPLETE!")
        print("="*80)
        print("\nYour audit trail has been generated successfully!")
        print(f"\nOutput files:")
        print(f"  1. outputs/audit_trail_{complaint_id}.json")
        print(f"  2. outputs/audit_index_{complaint_id}.csv")
        print(f"\nNext steps:")
        print(f"  1. Check the output files in the 'outputs/' directory")
        print(f"  2. Review the JSON for complete audit trail")
        print(f"  3. Open CSV in Excel for easy viewing")
        print(f"  4. Generate compliance reports for governance")
        print("\n" + "="*80)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
