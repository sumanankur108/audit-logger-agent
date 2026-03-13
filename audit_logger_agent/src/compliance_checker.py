"""
Compliance checking for audit logs

Validates against GDPR, SOX, and internal policy requirements.
"""

from __future__ import annotations
import logging
from typing import Any, Dict, List, TYPE_CHECKING

if TYPE_CHECKING:
    from src.audit_logger import AuditLogEntry


logger = logging.getLogger(__name__)


class ComplianceChecker:
    """Checks audit logs against compliance requirements"""
    
    def __init__(self):
        """Initialize compliance checker"""
        self.gdpr_requirements = {
            "data_minimization": "Only necessary data is logged",
            "data_retention": "Logs should be retained per policy",
            "consent": "Customer data processing is authorized",
            "transparency": "Audit logs document all data usage"
        }
        
        self.sox_requirements = {
            "accuracy": "All entries must be accurate and timestamped",
            "completeness": "All workflow steps must be logged",
            "authorization": "All actions must have proper authorization",
            "segregation": "Sensitive operations must be segregated"
        }
        
        self.internal_policies = {
            "max_resolution_time": 3600,  # seconds
            "require_all_validations": True,
            "require_customer_contact": True,
            "document_exceptions": True
        }
    
    def check_entry(self, entry: AuditLogEntry) -> Dict[str, Any]:
        """
        Check compliance of a single audit entry
        
        Args:
            entry: AuditLogEntry to check
        
        Returns:
            Dictionary with compliance status and flags
        """
        flags = []
        
        # Check for required validation status
        if entry.validation_status not in ["pass", "failed"]:
            flags.append("MISSING_VALIDATION_STATUS")
        
        # Check timestamp is present and valid
        if not entry.timestamp:
            flags.append("MISSING_TIMESTAMP")
        
        # Check for complete entry details
        if not entry.details:
            flags.append("MISSING_ENTRY_DETAILS")
        
        # GDPR checks
        if entry.details and "to" in entry.details:
            # Check for PII handling in communications
            if entry.workflow_step == "Customer_Communicator":
                if not self._check_gdpr_communication(entry.details):
                    flags.append("GDPR_COMMUNICATION_VIOLATION")
        
        # SOX checks
        if not self._check_sox_requirements(entry):
            flags.append("SOX_COMPLIANCE_ISSUE")
        
        # Policy compliance
        if entry.details and entry.details.get("validation_status") == "failed":
            flags.append("VALIDATION_FAILED")
        
        return {
            "compliant": len(flags) == 0,
            "flags": flags,
            "timestamp": entry.timestamp
        }
    
    def check_workflow(self, audit_trail: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check compliance of complete workflow
        
        Args:
            audit_trail: Complete audit trail for a complaint
        
        Returns:
            Compliance status and details
        """
        issues = []
        checks_passed = 0
        checks_total = 0
        
        # Check completeness
        checks_total += 1
        summary = audit_trail.get("summary", {})
        if summary.get("all_steps_completed"):
            checks_passed += 1
        else:
            issues.append({
                "check": "workflow_completeness",
                "status": "failed",
                "details": f"Missing steps: {summary.get('missing_steps', [])}"
            })
        
        # Check for exceptions
        checks_total += 1
        exceptions = audit_trail.get("exceptions", [])
        if not exceptions:
            checks_passed += 1
        else:
            issues.append({
                "check": "exception_handling",
                "status": "warning",
                "count": len(exceptions),
                "details": "Exceptions detected in workflow"
            })
        
        # Check all entries have validation
        checks_total += 1
        entries = audit_trail.get("audit_entries", [])
        invalid_entries = [e for e in entries if e.get("validation_status") != "pass"]
        if not invalid_entries:
            checks_passed += 1
        else:
            issues.append({
                "check": "entry_validation",
                "status": "warning",
                "count": len(invalid_entries),
                "details": f"{len(invalid_entries)} entries with validation issues"
            })
        
        # Check audit trail contains required agents
        checks_total += 1
        agents_present = {e.get("agent_id") for e in entries}
        required_agents = {"CLA-01", "ECA-01", "RPA-01", "CTA-01", "COM-01"}
        if required_agents.issubset(agents_present):
            checks_passed += 1
        else:
            issues.append({
                "check": "agent_presence",
                "status": "failed",
                "missing_agents": list(required_agents - agents_present)
            })
        
        compliance_status = "pass" if not issues else ("warning" if len(issues) == 1 else "review_required")
        
        return {
            "status": compliance_status,
            "checks_passed": checks_passed,
            "checks_total": checks_total,
            "details": issues
        }
    
    def _check_gdpr_communication(self, details: Dict[str, Any]) -> bool:
        """
        Check if communication complies with GDPR requirements
        
        Args:
            details: Communication details
        
        Returns:
            True if compliant, False otherwise
        """
        # Check for required GDPR compliance flags
        if "compliance" in details:
            compliance = details["compliance"]
            if isinstance(compliance, dict):
                return compliance.get("gdpr", False)
        return False
    
    def _check_sox_requirements(self, entry: AuditLogEntry) -> bool:
        """
        Check if entry meets SOX requirements
        
        Args:
            entry: Audit entry to check
        
        Returns:
            True if compliant, False otherwise
        """
        # SOX requires:
        # 1. Valid timestamp
        # 2. Proper agent ID
        # 3. Validation status
        # 4. Complete entry
        
        return bool(
            entry.timestamp
            and entry.agent_id
            and entry.validation_status
            and entry.workflow_step
        )
    
    def get_compliance_summary(self, logs: List[AuditLogEntry]) -> Dict[str, Any]:
        """
        Get overall compliance summary for a set of logs
        
        Args:
            logs: List of audit entries
        
        Returns:
            Compliance summary
        """
        if not logs:
            return {"status": "no_logs", "total_entries": 0}
        
        total_entries = len(logs)
        compliant_entries = 0
        compliance_flags = []
        
        for log in logs:
            result = self.check_entry(log)
            if result["compliant"]:
                compliant_entries += 1
            compliance_flags.extend(result.get("flags", []))
        
        compliance_rate = compliant_entries / total_entries if total_entries > 0 else 0
        
        return {
            "total_entries": total_entries,
            "compliant_entries": compliant_entries,
            "compliance_rate": compliance_rate,
            "compliance_flags": list(set(compliance_flags)),
            "status": "pass" if compliance_rate == 1.0 else ("warning" if compliance_rate > 0.8 else "review_required")
        }
