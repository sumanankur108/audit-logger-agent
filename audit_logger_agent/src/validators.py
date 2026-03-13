"""
Validators for audit log entries

Validates log completeness, data types, and schema compliance.
"""

from __future__ import annotations
import logging
from typing import Any, Dict, List, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from src.audit_logger import AuditLogEntry

logger = logging.getLogger(__name__)


class AuditLogValidator:
    """Validates audit log entries against schema and business rules"""
    
    def __init__(self):
        """Initialize validator"""
        self.required_fields = [
            "workflow_step",
            "agent_id",
            "timestamp",
            "status",
            "complaint_id",
            "customer_id"
        ]
        
        self.valid_statuses = [
            "classified",
            "evidence_ready",
            "plan_ready",
            "credit_approved",
            "message_sent",
            "completed",
            "failed",
            "clarification_requested",
            "exception_handling"
        ]
        
        self.valid_workflow_steps = [
            "Complaint_Classifier",
            "Evidence_Collector",
            "Remedy_Planner",
            "Credit_Trigger",
            "Customer_Communicator",
            "Audit_Logger"
        ]
    
    def validate_entry(self, entry: AuditLogEntry) -> Dict[str, Any]:
        """
        Validate a single audit log entry
        
        Args:
            entry: AuditLogEntry to validate
        
        Returns:
            Dictionary with validation result and any errors
        """
        errors = []
        
        # Check required fields
        for field in self.required_fields:
            value = getattr(entry, field, None)
            if value is None or (isinstance(value, str) and value.strip() == ""):
                errors.append(f"Missing required field: {field}")
        
        # Validate field types
        if not isinstance(entry.workflow_step, str):
            errors.append("workflow_step must be string")
        elif entry.workflow_step not in self.valid_workflow_steps:
            errors.append(
                f"Invalid workflow_step: {entry.workflow_step}. "
                f"Must be one of {self.valid_workflow_steps}"
            )
        
        if not isinstance(entry.agent_id, str):
            errors.append("agent_id must be string")
        elif not self._is_valid_agent_id(entry.agent_id):
            errors.append(f"Invalid agent_id format: {entry.agent_id}")
        
        if not isinstance(entry.complaint_id, str):
            errors.append("complaint_id must be string")
        elif not entry.complaint_id.startswith("CMP-"):
            errors.append(f"Invalid complaint_id format: {entry.complaint_id}")
        
        if not isinstance(entry.customer_id, str):
            errors.append("customer_id must be string")
        
        if not isinstance(entry.timestamp, str):
            errors.append("timestamp must be string")
        elif not self._is_valid_iso_timestamp(entry.timestamp):
            errors.append(f"Invalid timestamp format: {entry.timestamp}")
        
        if not isinstance(entry.status, str):
            errors.append("status must be string")
        elif entry.status not in self.valid_statuses:
            errors.append(
                f"Invalid status: {entry.status}. "
                f"Must be one of {self.valid_statuses}"
            )
        
        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "entry_id": f"{entry.complaint_id}:{entry.workflow_step}"
        }
    
    def validate_workflow(self, logs: List[AuditLogEntry]) -> Dict[str, Any]:
        """
        Validate a complete workflow (all logs for one complaint)
        
        Args:
            logs: List of AuditLogEntry objects for one complaint
        
        Returns:
            Validation result with details
        """
        errors = []
        warnings = []
        
        if not logs:
            return {
                "valid": False,
                "errors": ["No logs provided"],
                "warnings": []
            }
        
        # Check that all logs are for the same complaint
        complaint_ids = {log.complaint_id for log in logs}
        if len(complaint_ids) > 1:
            errors.append(f"Logs from multiple complaints: {complaint_ids}")
        
        # Check required workflow steps
        steps_present = {log.workflow_step for log in logs}
        required_steps = {
            "Complaint_Classifier",
            "Evidence_Collector",
            "Remedy_Planner",
            "Credit_Trigger",
            "Customer_Communicator"
        }
        missing_steps = required_steps - steps_present
        if missing_steps:
            warnings.append(f"Missing workflow steps: {missing_steps}")
        
        # Validate each entry
        for log in logs:
            validation = self.validate_entry(log)
            if not validation["valid"]:
                errors.extend(validation["errors"])
        
        # Check timestamp order
        sorted_logs = sorted(logs, key=lambda x: x.timestamp)
        for i in range(len(sorted_logs) - 1):
            if sorted_logs[i].timestamp > sorted_logs[i + 1].timestamp:
                warnings.append(
                    f"Timestamps not in order: "
                    f"{sorted_logs[i].workflow_step} after {sorted_logs[i + 1].workflow_step}"
                )
        
        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings,
            "steps_present": list(steps_present),
            "missing_steps": list(missing_steps)
        }
    
    @staticmethod
    def _is_valid_iso_timestamp(timestamp: str) -> bool:
        """Check if timestamp is valid ISO 8601 format"""
        try:
            # Handle both with and without 'Z' suffix
            ts = timestamp.rstrip('Z')
            datetime.fromisoformat(ts)
            return True
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def _is_valid_agent_id(agent_id: str) -> bool:
        """Check if agent_id matches expected format"""
        valid_prefixes = ["CLA", "ECA", "RPA", "CTA", "COM", "ALA"]
        return any(agent_id.startswith(prefix) for prefix in valid_prefixes)
