"""
Main entry point for Audit Logger Agent

Demonstrates how to use the agent in a complaint resolution workflow.
"""

import json
import logging
from pathlib import Path
from typing import Any, Dict, List

from src.autogen_agent import AutoGenAuditLoggerAgent


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main function demonstrating agent usage"""
    
    logger.info("=" * 80)
    logger.info("AUDIT LOGGER AGENT - COMPLAINT RESOLUTION WORKFLOW")
    logger.info("=" * 80)
    
    # Initialize agent
    agent = AutoGenAuditLoggerAgent(
        agent_id="AuditLoggerAgent",
        output_dir="outputs"
    )
    
    logger.info(f"Agent initialized: {agent.agent_id}")
    logger.info(f"AutoGen available: {agent.autogen_available}")
    
    # Example 1: Process individual agent output
    logger.info("\n" + "-" * 80)
    logger.info("EXAMPLE 1: Process Individual Agent Output")
    logger.info("-" * 80)
    
    classifier_output = {
        "complaint_id": "CMP-2025-00089",
        "customer_id": "100034",
        "category": "Delivery Delay",
        "severity_level": "Medium",
        "priority_tag": "P2",
        "routing_queue": "EvidenceCollector-Delivery",
        "accuracy_score": 0.97,
        "validation_status": "pass",
        "timestamp": "2025-11-28T17:06:56Z",
        "agent_id": "CLA-01",
        "workflow_step": "Complaint_Classifier"
    }
    
    result = agent.process_agent_output(
        agent_output=classifier_output,
        source_agent="CLA-01",
        workflow_step="Complaint_Classifier"
    )
    
    logger.info(f"Processing result: {json.dumps(result, indent=2)}")
    
    # Example 2: Load and process all agent outputs
    logger.info("\n" + "-" * 80)
    logger.info("EXAMPLE 2: Load and Process All Agent Outputs")
    logger.info("-" * 80)
    
    sample_data_dir = Path("../audit-logger-agent-files/Inputs")
    agent_outputs = []
    
    if sample_data_dir.exists():
        for json_file in sample_data_dir.glob("*.json"):
            try:
                with open(json_file, 'r') as f:
                    output = json.load(f)
                    agent_outputs.append(output)
                    logger.info(f"Loaded: {json_file.name}")
            except Exception as e:
                logger.error(f"Error loading {json_file}: {e}")
    else:
        logger.warning(f"Sample data directory not found: {sample_data_dir}")
    
    # Example 3: Aggregate complete workflow
    if agent_outputs:
        logger.info("\n" + "-" * 80)
        logger.info("EXAMPLE 3: Aggregate Complete Workflow")
        logger.info("-" * 80)
        
        complaint_id = agent_outputs[0].get("complaint_id", "CMP-2025-00089")
        
        audit_trail = agent.aggregate_workflow(
            complaint_id=complaint_id,
            agent_outputs=agent_outputs
        )
        
        logger.info(f"\nAudit Trail for {complaint_id}:")
        logger.info(f"  Total entries: {audit_trail['summary'].get('total_steps')}")
        logger.info(f"  Steps completed: {audit_trail['summary'].get('steps_completed')}")
        logger.info(f"  Missing steps: {audit_trail['summary'].get('missing_steps')}")
        logger.info(f"  All steps completed: {audit_trail['summary'].get('all_steps_completed')}")
        logger.info(f"  Compliance status: {audit_trail.get('compliance_status')}")
    
    # Example 4: Get compliance report
    logger.info("\n" + "-" * 80)
    logger.info("EXAMPLE 4: Generate Compliance Report")
    logger.info("-" * 80)
    
    compliance_report = agent.get_compliance_report()
    logger.info(f"Compliance Report:")
    logger.info(f"  Total entries: {compliance_report.get('total_entries')}")
    logger.info(f"  Valid entries: {compliance_report.get('valid_entries')}")
    logger.info(f"  Compliant entries: {compliance_report.get('compliant_entries')}")
    logger.info(f"  Compliance rate: {compliance_report.get('compliance_rate'):.2%}")
    logger.info(f"  Overall status: {compliance_report.get('overall_status')}")
    
    # Example 5: Get anomalies
    logger.info("\n" + "-" * 80)
    logger.info("EXAMPLE 5: Detect Anomalies")
    logger.info("-" * 80)
    
    anomalies = agent.get_anomalies()
    logger.info(f"Detected Anomalies:")
    logger.info(f"  Missing steps: {len(anomalies.get('missing_steps', []))}")
    logger.info(f"  Failed validations: {len(anomalies.get('failed_validations', []))}")
    logger.info(f"  Compliance issues: {len(anomalies.get('compliance_issues', []))}")
    
    # Example 6: Get agent summary
    logger.info("\n" + "-" * 80)
    logger.info("EXAMPLE 6: Agent Summary")
    logger.info("-" * 80)
    
    summary = agent.get_agent_summary()
    logger.info(f"Agent Summary:")
    logger.info(f"  Total logs: {summary.get('total_logs_processed')}")
    logger.info(f"  Total exceptions: {summary.get('total_exceptions')}")
    logger.info(f"  Unique complaints: {summary.get('unique_complaints')}")
    logger.info(f"  Unique customers: {summary.get('unique_customers')}")
    logger.info(f"  Validation pass rate: {summary.get('validation_pass_rate'):.2%}")
    logger.info(f"  Compliance status: {summary.get('compliance_status')}")
    
    # Example 7: Export data
    if agent_outputs:
        logger.info("\n" + "-" * 80)
        logger.info("EXAMPLE 7: Export Audit Data")
        logger.info("-" * 80)
        
        files = agent.export_audit_data(complaint_id=complaint_id, format="both")
        logger.info(f"Exported files:")
        for file_type, file_path in files.items():
            if file_path:
                logger.info(f"  {file_type}: {file_path}")
    
    logger.info("\n" + "=" * 80)
    logger.info("AUDIT LOGGER AGENT DEMONSTRATION COMPLETED")
    logger.info("=" * 80)


if __name__ == "__main__":
    main()
