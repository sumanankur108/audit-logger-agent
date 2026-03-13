"""
Report generation for audit trails

Generates compliance reports, summary statistics, and audit indices.
"""

from __future__ import annotations
import logging
from typing import Any, Dict, List, TYPE_CHECKING
from collections import defaultdict
from datetime import datetime

if TYPE_CHECKING:
    from src.audit_logger import AuditLogEntry


logger = logging.getLogger(__name__)


class AuditReportGenerator:
    """Generates audit reports and compliance summaries"""
    
    def generate_compliance_report(
        self,
        logs: List[AuditLogEntry]
    ) -> Dict[str, Any]:
        """
        Generate comprehensive compliance report
        
        Args:
            logs: List of audit entries
        
        Returns:
            Compliance report
        """
        if not logs:
            return {
                "report_type": "compliance",
                "total_entries": 0,
                "status": "no_data",
                "generated_at": datetime.utcnow().isoformat() + "Z"
            }
        
        # Group logs by complaint
        logs_by_complaint = defaultdict(list)
        for log in logs:
            logs_by_complaint[log.complaint_id].append(log)
        
        # Generate report for each complaint
        complaint_reports = {}
        for complaint_id, complaint_logs in logs_by_complaint.items():
            complaint_reports[complaint_id] = self._generate_complaint_report(complaint_logs)
        
        # Calculate overall metrics
        total_logs = len(logs)
        valid_logs = len([log for log in logs if log.validation_status == "pass"])
        compliant_logs = len([log for log in logs if not log.compliance_flags])
        
        return {
            "report_type": "compliance",
            "generated_at": datetime.utcnow().isoformat() + "Z",
            "total_entries": total_logs,
            "valid_entries": valid_logs,
            "compliant_entries": compliant_logs,
            "validation_rate": valid_logs / total_logs if total_logs > 0 else 0,
            "compliance_rate": compliant_logs / total_logs if total_logs > 0 else 0,
            "total_complaints": len(complaint_reports),
            "complaint_reports": complaint_reports,
            "overall_status": self._determine_overall_status(complaint_reports)
        }
    
    def generate_audit_summary(self, logs: List[AuditLogEntry]) -> Dict[str, Any]:
        """
        Generate audit summary with key metrics
        
        Args:
            logs: List of audit entries
        
        Returns:
            Audit summary
        """
        if not logs:
            return {"status": "no_logs"}
        
        # Group by workflow step
        by_step = defaultdict(int)
        by_agent = defaultdict(int)
        by_status = defaultdict(int)
        
        for log in logs:
            by_step[log.workflow_step] += 1
            by_agent[log.agent_id] += 1
            by_status[log.status] += 1
        
        # Calculate time span
        timestamps = sorted([log.timestamp for log in logs])
        start_time = timestamps[0] if timestamps else None
        end_time = timestamps[-1] if timestamps else None
        
        return {
            "total_logs": len(logs),
            "unique_complaints": len(set(log.complaint_id for log in logs)),
            "unique_customers": len(set(log.customer_id for log in logs)),
            "unique_agents": len(set(log.agent_id for log in logs)),
            "by_workflow_step": dict(by_step),
            "by_agent": dict(by_agent),
            "by_status": dict(by_status),
            "time_span": {
                "start": start_time,
                "end": end_time
            },
            "generated_at": datetime.utcnow().isoformat() + "Z"
        }
    
    def generate_exception_report(self, logs: List[AuditLogEntry]) -> Dict[str, Any]:
        """
        Generate report of exceptions and failed validations
        
        Args:
            logs: List of audit entries
        
        Returns:
            Exception report
        """
        failed_logs = [log for log in logs if log.validation_status == "failed"]
        logs_with_flags = [log for log in logs if log.compliance_flags]
        
        exceptions = []
        for log in failed_logs:
            exceptions.append({
                "complaint_id": log.complaint_id,
                "workflow_step": log.workflow_step,
                "agent_id": log.agent_id,
                "timestamp": log.timestamp,
                "type": "validation_failure",
                "details": log.details
            })
        
        for log in logs_with_flags:
            exceptions.append({
                "complaint_id": log.complaint_id,
                "workflow_step": log.workflow_step,
                "agent_id": log.agent_id,
                "timestamp": log.timestamp,
                "type": "compliance_flag",
                "flags": log.compliance_flags,
                "details": log.details
            })
        
        return {
            "report_type": "exceptions",
            "generated_at": datetime.utcnow().isoformat() + "Z",
            "total_exceptions": len(exceptions),
            "by_type": {
                "validation_failures": len(failed_logs),
                "compliance_flags": len(logs_with_flags)
            },
            "exceptions": exceptions
        }
    
    def generate_anomaly_report(self, logs: List[AuditLogEntry]) -> Dict[str, Any]:
        """
        Generate report of detected anomalies
        
        Args:
            logs: List of audit entries
        
        Returns:
            Anomaly report
        """
        anomalies = []
        
        # Check for missing workflow steps
        logs_by_complaint = defaultdict(list)
        for log in logs:
            logs_by_complaint[log.complaint_id].append(log)
        
        required_steps = {
            "Complaint_Classifier",
            "Evidence_Collector",
            "Remedy_Planner",
            "Credit_Trigger",
            "Customer_Communicator"
        }
        
        for complaint_id, complaint_logs in logs_by_complaint.items():
            steps_present = {log.workflow_step for log in complaint_logs}
            missing_steps = required_steps - steps_present
            if missing_steps:
                anomalies.append({
                    "type": "missing_workflow_steps",
                    "complaint_id": complaint_id,
                    "missing_steps": list(missing_steps)
                })
        
        # Check for duplicate agents in same workflow
        for complaint_id, complaint_logs in logs_by_complaint.items():
            step_agents = defaultdict(list)
            for log in complaint_logs:
                step_agents[log.workflow_step].append(log.agent_id)
            
            for step, agents in step_agents.items():
                if len(agents) > 1 and len(set(agents)) < len(agents):
                    anomalies.append({
                        "type": "duplicate_agent_execution",
                        "complaint_id": complaint_id,
                        "workflow_step": step,
                        "agent_ids": agents
                    })
        
        return {
            "report_type": "anomalies",
            "generated_at": datetime.utcnow().isoformat() + "Z",
            "total_anomalies": len(anomalies),
            "anomalies": anomalies
        }
    
    def _generate_complaint_report(self, complaint_logs: List[AuditLogEntry]) -> Dict[str, Any]:
        """Generate report for a single complaint"""
        return {
            "complaint_id": complaint_logs[0].complaint_id,
            "customer_id": complaint_logs[0].customer_id,
            "total_entries": len(complaint_logs),
            "workflow_steps": list({log.workflow_step for log in complaint_logs}),
            "all_valid": all(log.validation_status == "pass" for log in complaint_logs),
            "all_compliant": all(not log.compliance_flags for log in complaint_logs),
            "start_time": min(log.timestamp for log in complaint_logs),
            "end_time": max(log.timestamp for log in complaint_logs)
        }
    
    @staticmethod
    def _determine_overall_status(complaint_reports: Dict[str, Any]) -> str:
        """Determine overall compliance status"""
        if not complaint_reports:
            return "no_data"
        
        all_valid = all(report.get("all_valid") for report in complaint_reports.values())
        all_compliant = all(report.get("all_compliant") for report in complaint_reports.values())
        
        if all_valid and all_compliant:
            return "pass"
        elif all_valid or all_compliant:
            return "warning"
        else:
            return "review_required"
