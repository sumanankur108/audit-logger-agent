"""
Audit Logger Agent - Complaint Resolution Audit Trail Management

This module implements an autonomous agent that maintains comprehensive audit logs
for the complaint resolution workflow. It aggregates logs from all agents, validates
compliance, and generates audit trails.
"""

import json
import logging
from datetime import datetime
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, asdict
import csv
from pathlib import Path

from src.validators import AuditLogValidator
from src.compliance_checker import ComplianceChecker
from src.report_generator import AuditReportGenerator


logger = logging.getLogger(__name__)


@dataclass
class AuditLogEntry:
    """Represents a single audit log entry"""
    workflow_step: str
    agent_id: str
    timestamp: str
    status: str
    complaint_id: str
    customer_id: str
    details: Optional[Dict[str, Any]] = None
    validation_status: Optional[str] = None
    compliance_flags: Optional[List[str]] = None


class AuditLoggerAgent:
    """
    Autonomous Audit Logger Agent
    
    Responsibilities:
    1. Aggregate logs from all upstream agents
    2. Validate log completeness and accuracy
    3. Check compliance with regulations (GDPR, SOX, internal policies)
    4. Detect anomalies and process gaps
    5. Generate comprehensive audit trails and reports
    6. Maintain immutable audit records
    """
    
    def __init__(
        self,
        agent_id: str = "ALA-01",
        config_path: str = "config/audit_config.json",
        output_dir: str = "outputs"
    ):
        """
        Initialize the Audit Logger Agent
        
        Args:
            agent_id: Unique identifier for this agent
            config_path: Path to configuration file
            output_dir: Directory to store audit outputs
        """
        self.agent_id = agent_id
        self.config_path = config_path
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Initialize components
        self.validator = AuditLogValidator()
        self.compliance_checker = ComplianceChecker()
        self.report_generator = AuditReportGenerator()
        
        # Store audit logs
        self.audit_logs: List[AuditLogEntry] = []
        self.exceptions: List[Dict[str, Any]] = []
        self.compliance_report: Dict[str, Any] = {}
        
        self._load_config()
        logger.info(f"Audit Logger Agent {self.agent_id} initialized")
    
    def _load_config(self) -> None:
        """Load configuration from file"""
        try:
            if Path(self.config_path).exists():
                with open(self.config_path, 'r') as f:
                    self.config = json.load(f)
            else:
                self.config = self._get_default_config()
        except Exception as e:
            logger.warning(f"Could not load config from {self.config_path}: {e}")
            self.config = self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Return default configuration"""
        return {
            "compliance_rules": {
                "require_all_steps": True,
                "max_step_duration_minutes": 30,
                "require_validation": True,
                "require_timestamp": True
            },
            "audit_fields": [
                "workflow_step",
                "agent_id",
                "timestamp",
                "status",
                "complaint_id",
                "customer_id"
            ],
            "workflow_steps": [
                "Complaint_Classifier",
                "Evidence_Collector",
                "Remedy_Planner",
                "Credit_Trigger",
                "Customer_Communicator",
                "Audit_Logger"
            ]
        }
    
    def process_agent_output(
        self,
        agent_output: Dict[str, Any],
        workflow_step: str,
        agent_id: str
    ) -> Dict[str, Any]:
        """
        Process output from an upstream agent and create audit entry
        
        Args:
            agent_output: Output dictionary from the agent
            workflow_step: Name of the workflow step
            agent_id: ID of the agent producing this output
        
        Returns:
            Dictionary containing processing result with validation status
        """
        try:
            # Extract complaint_id and customer_id from agent output
            complaint_id = agent_output.get("complaint_id")
            customer_id = agent_output.get("customer_id")
            
            if not complaint_id or not customer_id:
                return {
                    "status": "failed",
                    "error": "Missing complaint_id or customer_id",
                    "agent_id": agent_id
                }
            
            # Create audit log entry
            entry = AuditLogEntry(
                workflow_step=workflow_step,
                agent_id=agent_id,
                timestamp=datetime.utcnow().isoformat() + "Z",
                status=agent_output.get("status", "completed"),
                complaint_id=complaint_id,
                customer_id=customer_id,
                details=agent_output,
                validation_status=agent_output.get("validation_status", "unknown")
            )
            
            # Validate the entry
            validation_result = self.validator.validate_entry(entry)
            if not validation_result["valid"]:
                entry.validation_status = "failed"
                self.exceptions.append({
                    "complaint_id": complaint_id,
                    "workflow_step": workflow_step,
                    "agent_id": agent_id,
                    "error": validation_result["errors"],
                    "timestamp": entry.timestamp
                })
            else:
                entry.validation_status = "pass"
            
            # Check compliance
            compliance_result = self.compliance_checker.check_entry(entry)
            entry.compliance_flags = compliance_result.get("flags", [])
            
            # Add to audit logs
            self.audit_logs.append(entry)
            
            logger.info(
                f"Processed agent output from {agent_id} for complaint {complaint_id}: "
                f"validation={entry.validation_status}, compliance_flags={entry.compliance_flags}"
            )
            
            return {
                "status": "success",
                "complaint_id": complaint_id,
                "agent_id": agent_id,
                "validation_status": entry.validation_status,
                "compliance_flags": entry.compliance_flags,
                "timestamp": entry.timestamp
            }
        
        except Exception as e:
            logger.error(f"Error processing agent output from {agent_id}: {e}")
            return {
                "status": "failed",
                "error": str(e),
                "agent_id": agent_id
            }
    
    def aggregate_workflow_logs(
        self,
        complaint_id: str,
        agent_outputs: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Aggregate logs for a complete workflow execution
        
        Args:
            complaint_id: Unique complaint identifier
            agent_outputs: List of outputs from all agents in the workflow
        
        Returns:
            Aggregated audit trail for the complaint
        """
        try:
            # Process each agent output
            for agent_output in agent_outputs:
                workflow_step = agent_output.get("workflow_step", "Unknown")
                agent_id = agent_output.get("agent_id", "Unknown")
                self.process_agent_output(agent_output, workflow_step, agent_id)
            
            # Filter logs for this complaint
            complaint_logs = [
                log for log in self.audit_logs
                if log.complaint_id == complaint_id
            ]
            
            # Check if all required steps are present
            steps_present = {log.workflow_step for log in complaint_logs}
            missing_steps = (
                set(self.config.get("workflow_steps", [])) - steps_present
            )
            
            # Create aggregated audit trail
            audit_trail = {
                "complaint_id": complaint_id,
                "audit_entries": [asdict(log) for log in complaint_logs],
                "summary": {
                    "total_steps": len(complaint_logs),
                    "steps_completed": list(steps_present),
                    "missing_steps": list(missing_steps),
                    "start_timestamp": min(
                        (log.timestamp for log in complaint_logs),
                        default=None
                    ),
                    "end_timestamp": max(
                        (log.timestamp for log in complaint_logs),
                        default=None
                    ),
                    "all_steps_completed": len(missing_steps) == 0
                },
                "exceptions": [e for e in self.exceptions if e["complaint_id"] == complaint_id],
                "compliance_status": "pass"  # Will be updated after compliance checks
            }
            
            # Run compliance checks
            compliance_result = self.compliance_checker.check_workflow(audit_trail)
            audit_trail["compliance_status"] = compliance_result["status"]
            audit_trail["compliance_checks"] = compliance_result["details"]
            
            logger.info(f"Aggregated audit trail for complaint {complaint_id}")
            return audit_trail
        
        except Exception as e:
            logger.error(f"Error aggregating workflow logs for {complaint_id}: {e}")
            return {
                "complaint_id": complaint_id,
                "status": "failed",
                "error": str(e)
            }
    
    def generate_audit_trail_json(
        self,
        complaint_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate JSON audit trail
        
        Args:
            complaint_id: Optional complaint ID to filter. If None, returns all logs.
        
        Returns:
            Audit trail in JSON format
        """
        if complaint_id:
            logs = [
                asdict(log) for log in self.audit_logs
                if log.complaint_id == complaint_id
            ]
        else:
            logs = [asdict(log) for log in self.audit_logs]
        
        return {
            "audit": logs,
            "generated_by": self.agent_id,
            "generated_at": datetime.utcnow().isoformat() + "Z",
            "total_entries": len(logs)
        }
    
    def generate_audit_index_csv(
        self,
        complaint_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Generate CSV index of audit entries
        
        Args:
            complaint_id: Optional complaint ID to filter.
        
        Returns:
            List of audit entries formatted for CSV export
        """
        if complaint_id:
            logs = [
                log for log in self.audit_logs
                if log.complaint_id == complaint_id
            ]
        else:
            logs = self.audit_logs
        
        csv_rows = []
        for log in logs:
            row = {
                "workflow_step": log.workflow_step,
                "agent_id": log.agent_id,
                "timestamp": log.timestamp,
                "status": log.status,
                "complaint_id": log.complaint_id,
                "customer_id": log.customer_id,
                "validation_status": log.validation_status
            }
            csv_rows.append(row)
        
        return csv_rows
    
    def save_audit_trail(
        self,
        complaint_id: str,
        output_prefix: str = "audit_trail"
    ) -> Dict[str, str]:
        """
        Save audit trail to both JSON and CSV files
        
        Args:
            complaint_id: Complaint ID for audit trail
            output_prefix: Prefix for output files
        
        Returns:
            Dictionary with paths to saved files
        """
        try:
            # Generate JSON audit trail
            audit_json = self.generate_audit_trail_json(complaint_id)
            json_file = self.output_dir / f"{output_prefix}_{complaint_id}.json"
            with open(json_file, 'w') as f:
                json.dump(audit_json, f, indent=2)
            logger.info(f"Saved JSON audit trail to {json_file}")
            
            # Generate CSV index
            csv_rows = self.generate_audit_index_csv(complaint_id)
            csv_file = self.output_dir / f"{output_prefix}_index_{complaint_id}.csv"
            if csv_rows:
                with open(csv_file, 'w', newline='') as f:
                    writer = csv.DictWriter(f, fieldnames=csv_rows[0].keys())
                    writer.writeheader()
                    writer.writerows(csv_rows)
                logger.info(f"Saved CSV audit index to {csv_file}")
            
            return {
                "json_file": str(json_file),
                "csv_file": str(csv_file)
            }
        
        except Exception as e:
            logger.error(f"Error saving audit trail for {complaint_id}: {e}")
            return {"status": "failed", "error": str(e)}
    
    def generate_compliance_report(
        self,
        complaint_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate comprehensive compliance report
        
        Args:
            complaint_id: Optional complaint ID for focused report.
        
        Returns:
            Compliance report dictionary
        """
        if complaint_id:
            logs = [
                log for log in self.audit_logs
                if log.complaint_id == complaint_id
            ]
        else:
            logs = self.audit_logs
        
        report = self.report_generator.generate_compliance_report(logs)
        return report
    
    def detect_anomalies(self) -> Dict[str, Any]:
        """
        Detect anomalies and process gaps in audit logs
        
        Returns:
            Dictionary containing detected anomalies
        """
        anomalies = {
            "missing_steps": [],
            "failed_validations": [],
            "compliance_issues": [],
            "timestamp_gaps": []
        }
        
        # Check for failed validations
        for log in self.audit_logs:
            if log.validation_status == "failed":
                anomalies["failed_validations"].append({
                    "complaint_id": log.complaint_id,
                    "workflow_step": log.workflow_step,
                    "agent_id": log.agent_id,
                    "timestamp": log.timestamp
                })
            
            if log.compliance_flags:
                anomalies["compliance_issues"].extend([
                    {
                        "complaint_id": log.complaint_id,
                        "flag": flag,
                        "workflow_step": log.workflow_step
                    }
                    for flag in log.compliance_flags
                ])
        
        # Check for missing steps per complaint
        complaint_ids = {log.complaint_id for log in self.audit_logs}
        for complaint_id in complaint_ids:
            steps = {log.workflow_step for log in self.audit_logs if log.complaint_id == complaint_id}
            missing = set(self.config.get("workflow_steps", [])) - steps
            if missing:
                anomalies["missing_steps"].append({
                    "complaint_id": complaint_id,
                    "missing_steps": list(missing)
                })
        
        logger.info(f"Detected anomalies: {len(self.exceptions)} exceptions")
        return anomalies
    
    def get_agent_summary(self) -> Dict[str, Any]:
        """
        Get summary of agent activity and statistics
        
        Returns:
            Summary statistics
        """
        return {
            "agent_id": self.agent_id,
            "total_logs_processed": len(self.audit_logs),
            "total_exceptions": len(self.exceptions),
            "unique_complaints": len(set(log.complaint_id for log in self.audit_logs)),
            "unique_customers": len(set(log.customer_id for log in self.audit_logs)),
            "validation_pass_rate": (
                len([log for log in self.audit_logs if log.validation_status == "pass"]) 
                / len(self.audit_logs) 
                if self.audit_logs 
                else 0
            ),
            "compliance_status": "pass" if not any(
                log.compliance_flags for log in self.audit_logs
            ) else "review_required"
        }
