"""
Test suite for Audit Logger Agent

Tests the agent's ability to:
1. Process agent outputs
2. Aggregate workflow logs
3. Validate compliance
4. Generate reports
5. Detect anomalies
"""

import json
import logging
from pathlib import Path
from src.audit_logger import AuditLoggerAgent
from src.autogen_agent import AutoGenAuditLoggerAgent


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class TestAuditLogger:
    """Test suite for Audit Logger Agent"""
    
    def __init__(self):
        """Initialize test environment"""
        self.audit_logger = AuditLoggerAgent(
            agent_id="ALA-01",
            output_dir="tests/outputs"
        )
        self.autogen_agent = AutoGenAuditLoggerAgent(
            output_dir="tests/outputs"
        )
        
        # Sample data paths
        self.data_dir = Path("../audit-logger-agent-files/Inputs")
        self.output_base_dir = Path("../audit-logger-agent-files/Outputs")
    
    def load_sample_data(self):
        """Load sample input files"""
        data = {}
        
        input_files = [
            "classification_output_01.json",
            "evidence_packet_output_01.json",
            "resolution_plan_output_01.json",
            "credit_confirmation_output_01.json",
            "resolution_message_output_01.json"
        ]
        
        for file in input_files:
            file_path = self.data_dir / file
            if file_path.exists():
                with open(file_path, 'r') as f:
                    data[file] = json.load(f)
                    logger.info(f"Loaded {file}")
            else:
                logger.warning(f"File not found: {file_path}")
        
        return data
    
    def test_process_agent_outputs(self):
        """Test processing individual agent outputs"""
        logger.info("=" * 80)
        logger.info("TEST: Process Individual Agent Outputs")
        logger.info("=" * 80)
        
        sample_data = self.load_sample_data()
        
        if not sample_data:
            logger.warning("No sample data available")
            return
        
        # Process each agent output
        for filename, output in sample_data.items():
            workflow_step = output.get("workflow_step", "Unknown")
            agent_id = output.get("agent_id", "Unknown")
            
            result = self.audit_logger.process_agent_output(
                agent_output=output,
                workflow_step=workflow_step,
                agent_id=agent_id
            )
            
            logger.info(f"Processed {filename}:")
            logger.info(f"  Status: {result.get('status')}")
            logger.info(f"  Validation: {result.get('validation_status')}")
            logger.info(f"  Compliance Flags: {result.get('compliance_flags')}")
    
    def test_aggregate_workflow(self):
        """Test workflow aggregation"""
        logger.info("=" * 80)
        logger.info("TEST: Aggregate Complete Workflow")
        logger.info("=" * 80)
        
        sample_data = self.load_sample_data()
        
        if not sample_data:
            logger.warning("No sample data available")
            return
        
        # Extract complaint ID from first output
        first_output = list(sample_data.values())[0]
        complaint_id = first_output.get("complaint_id", "CMP-2025-00089")
        
        # Aggregate workflow
        agent_outputs = list(sample_data.values())
        audit_trail = self.audit_logger.aggregate_workflow_logs(
            complaint_id=complaint_id,
            agent_outputs=agent_outputs
        )
        
        logger.info(f"Aggregated workflow for complaint {complaint_id}")
        logger.info(f"  Total entries: {audit_trail['summary'].get('total_steps')}")
        logger.info(f"  All steps completed: {audit_trail['summary'].get('all_steps_completed')}")
        logger.info(f"  Compliance status: {audit_trail.get('compliance_status')}")
        
        return audit_trail
    
    def test_generate_reports(self):
        """Test report generation"""
        logger.info("=" * 80)
        logger.info("TEST: Generate Reports")
        logger.info("=" * 80)
        
        sample_data = self.load_sample_data()
        
        if not sample_data:
            logger.warning("No sample data available")
            return
        
        # Process all data first
        for filename, output in sample_data.items():
            workflow_step = output.get("workflow_step", "Unknown")
            agent_id = output.get("agent_id", "Unknown")
            self.audit_logger.process_agent_output(output, workflow_step, agent_id)
        
        # Generate reports
        compliance_report = self.audit_logger.generate_compliance_report()
        logger.info("Compliance Report:")
        logger.info(f"  Total entries: {compliance_report.get('total_entries')}")
        logger.info(f"  Valid entries: {compliance_report.get('valid_entries')}")
        logger.info(f"  Compliance rate: {compliance_report.get('compliance_rate'):.2%}")
        logger.info(f"  Overall status: {compliance_report.get('overall_status')}")
        
        # Agent summary
        summary = self.audit_logger.get_agent_summary()
        logger.info("Agent Summary:")
        logger.info(f"  Total logs processed: {summary.get('total_logs_processed')}")
        logger.info(f"  Total exceptions: {summary.get('total_exceptions')}")
        logger.info(f"  Unique complaints: {summary.get('unique_complaints')}")
        logger.info(f"  Validation pass rate: {summary.get('validation_pass_rate'):.2%}")
    
    def test_anomaly_detection(self):
        """Test anomaly detection"""
        logger.info("=" * 80)
        logger.info("TEST: Detect Anomalies")
        logger.info("=" * 80)
        
        sample_data = self.load_sample_data()
        
        if not sample_data:
            logger.warning("No sample data available")
            return
        
        # Process data
        for filename, output in sample_data.items():
            workflow_step = output.get("workflow_step", "Unknown")
            agent_id = output.get("agent_id", "Unknown")
            self.audit_logger.process_agent_output(output, workflow_step, agent_id)
        
        # Detect anomalies
        anomalies = self.audit_logger.detect_anomalies()
        logger.info("Detected Anomalies:")
        logger.info(f"  Missing steps: {len(anomalies.get('missing_steps', []))}")
        logger.info(f"  Failed validations: {len(anomalies.get('failed_validations', []))}")
        logger.info(f"  Compliance issues: {len(anomalies.get('compliance_issues', []))}")
    
    def test_export_outputs(self):
        """Test exporting audit data"""
        logger.info("=" * 80)
        logger.info("TEST: Export Audit Data")
        logger.info("=" * 80)
        
        sample_data = self.load_sample_data()
        
        if not sample_data:
            logger.warning("No sample data available")
            return
        
        # Process data
        first_output = list(sample_data.values())[0]
        complaint_id = first_output.get("complaint_id", "CMP-2025-00089")
        
        for filename, output in sample_data.items():
            workflow_step = output.get("workflow_step", "Unknown")
            agent_id = output.get("agent_id", "Unknown")
            self.audit_logger.process_agent_output(output, workflow_step, agent_id)
        
        # Export data
        files = self.audit_logger.save_audit_trail(complaint_id)
        logger.info(f"Saved audit trail:")
        for file_type, file_path in files.items():
            logger.info(f"  {file_type}: {file_path}")
    
    def run_all_tests(self):
        """Run all test cases"""
        logger.info("\n" + "=" * 80)
        logger.info("RUNNING AUDIT LOGGER AGENT TEST SUITE")
        logger.info("=" * 80 + "\n")
        
        try:
            self.test_process_agent_outputs()
            self.test_aggregate_workflow()
            self.test_generate_reports()
            self.test_anomaly_detection()
            self.test_export_outputs()
            
            logger.info("\n" + "=" * 80)
            logger.info("ALL TESTS COMPLETED SUCCESSFULLY")
            logger.info("=" * 80)
        
        except Exception as e:
            logger.error(f"Test suite failed: {e}", exc_info=True)


if __name__ == "__main__":
    tester = TestAuditLogger()
    tester.run_all_tests()
