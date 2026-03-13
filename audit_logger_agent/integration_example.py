"""
Simple Integration Example - How to Use in Your Orchestrator

This shows exactly how to integrate the Audit Logger Agent
into your complaint resolution orchestrator.
"""

from src.autogen_agent import AutoGenAuditLoggerAgent


class ComplaintOrchestrator:
    """
    Example orchestrator showing how to integrate the Audit Logger Agent
    """
    
    def __init__(self):
        """Initialize orchestrator with Audit Logger Agent"""
        self.audit_agent = AutoGenAuditLoggerAgent(
            agent_id="OrchestrationAuditLogger",
            output_dir="outputs"
        )
        self.all_outputs = []
    
    def process_complaint(self, complaint_id, complaint_data):
        """
        Process a complaint through the entire workflow
        
        Args:
            complaint_id: Complaint identifier
            complaint_data: Raw complaint data
        """
        
        print(f"\n{'='*80}")
        print(f"Processing Complaint: {complaint_id}")
        print(f"{'='*80}")
        
        # Step 1: Classify Complaint
        print("\n[1/5] Running Complaint Classifier...")
        classifier_output = self._run_classifier_agent(complaint_id, complaint_data)
        self.all_outputs.append(classifier_output)
        self._log_to_audit("CLA-01", "Complaint_Classifier", classifier_output)
        
        # Step 2: Collect Evidence
        print("[2/5] Running Evidence Collector...")
        evidence_output = self._run_evidence_agent(complaint_id, classifier_output)
        self.all_outputs.append(evidence_output)
        self._log_to_audit("ECA-01", "Evidence_Collector", evidence_output)
        
        # Step 3: Plan Remedy
        print("[3/5] Running Remedy Planner...")
        remedy_output = self._run_remedy_agent(complaint_id, evidence_output)
        self.all_outputs.append(remedy_output)
        self._log_to_audit("RPA-01", "Remedy_Planner", remedy_output)
        
        # Step 4: Trigger Credit
        print("[4/5] Running Credit Trigger...")
        credit_output = self._run_credit_agent(complaint_id, remedy_output)
        self.all_outputs.append(credit_output)
        self._log_to_audit("CTA-01", "Credit_Trigger", credit_output)
        
        # Step 5: Communicate with Customer
        print("[5/5] Running Customer Communicator...")
        message_output = self._run_communicator_agent(complaint_id, credit_output)
        self.all_outputs.append(message_output)
        self._log_to_audit("COM-01", "Customer_Communicator", message_output)
        
        # Generate Final Audit Trail
        print("\nGenerating Final Audit Trail...")
        final_audit = self.audit_agent.aggregate_workflow(
            complaint_id=complaint_id,
            agent_outputs=self.all_outputs
        )
        
        # Export Results
        print("Exporting Results...")
        files = self.audit_agent.export_audit_data(
            complaint_id=complaint_id,
            format="both"
        )
        
        return {
            "complaint_id": complaint_id,
            "status": "completed",
            "audit_trail": final_audit,
            "output_files": files
        }
    
    def _log_to_audit(self, agent_id, workflow_step, output):
        """
        Log agent output to audit agent
        
        Args:
            agent_id: ID of the agent
            workflow_step: Name of the workflow step
            output: Output from the agent
        """
        result = self.audit_agent.process_agent_output(
            agent_output=output,
            source_agent=agent_id,
            workflow_step=workflow_step
        )
        
        if result["status"] == "success":
            print(f"  ✓ Logged to audit trail")
            print(f"    Validation: {result['validation_status']}")
        else:
            print(f"  ⚠ Audit logging issue: {result.get('error')}")
    
    # Mock agent implementations (replace with real agents)
    
    def _run_classifier_agent(self, complaint_id, complaint_data):
        """Mock classifier agent"""
        return {
            "complaint_id": complaint_id,
            "customer_id": complaint_data.get("customer_id", "100034"),
            "workflow_step": "Complaint_Classifier",
            "agent_id": "CLA-01",
            "timestamp": "2025-11-28T17:06:56Z",
            "status": "classified",
            "validation_status": "pass",
            "category": "Delivery Delay",
            "severity_level": "Medium",
            "priority_tag": "P2"
        }
    
    def _run_evidence_agent(self, complaint_id, classifier_output):
        """Mock evidence collector agent"""
        return {
            "complaint_id": complaint_id,
            "customer_id": classifier_output["customer_id"],
            "workflow_step": "Evidence_Collector",
            "agent_id": "ECA-01",
            "timestamp": "2025-11-28T17:06:56Z",
            "status": "evidence_ready",
            "validation_status": "pass",
            "evidence_items": 5
        }
    
    def _run_remedy_agent(self, complaint_id, evidence_output):
        """Mock remedy planner agent"""
        return {
            "complaint_id": complaint_id,
            "customer_id": evidence_output["customer_id"],
            "workflow_step": "Remedy_Planner",
            "agent_id": "RPA-01",
            "timestamp": "2025-11-28T17:06:56Z",
            "status": "plan_ready",
            "validation_status": "pass",
            "actions": ["Expedite", "GoodwillCredit"],
            "estimated_cost": 2299.5
        }
    
    def _run_credit_agent(self, complaint_id, remedy_output):
        """Mock credit trigger agent"""
        return {
            "complaint_id": complaint_id,
            "customer_id": remedy_output["customer_id"],
            "workflow_step": "Credit_Trigger",
            "agent_id": "CTA-01",
            "timestamp": "2025-11-28T17:06:56Z",
            "status": "credit_approved",
            "validation_status": "pass",
            "amount": 2299.5,
            "currency": "INR",
            "credit_doc": "CR-2025-00221"
        }
    
    def _run_communicator_agent(self, complaint_id, credit_output):
        """Mock customer communicator agent"""
        return {
            "complaint_id": complaint_id,
            "customer_id": credit_output["customer_id"],
            "workflow_step": "Customer_Communicator",
            "agent_id": "COM-01",
            "timestamp": "2025-11-28T17:06:56Z",
            "status": "message_sent",
            "validation_status": "pass",
            "recipient": "customer@example.com",
            "channel": "email",
            "tone": "empathetic"
        }


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    
    print("\n" + "🚀 "*40)
    print("ORCHESTRATOR WITH AUDIT LOGGER INTEGRATION")
    print("🚀 "*40)
    
    # Create orchestrator
    orchestrator = ComplaintOrchestrator()
    
    # Process a complaint
    complaint = {
        "complaint_id": "CMP-2025-00089",
        "customer_id": "100034",
        "text": "My delivery is delayed"
    }
    
    result = orchestrator.process_complaint(
        complaint_id=complaint["complaint_id"],
        complaint_data=complaint
    )
    
    # Display results
    print("\n" + "="*80)
    print("FINAL RESULT")
    print("="*80)
    
    print(f"\nComplaint: {result['complaint_id']}")
    print(f"Status: {result['status']}")
    print(f"\nAudit Trail Summary:")
    print(f"  Steps completed: {result['audit_trail']['summary']['steps_completed']}")
    print(f"  Compliance status: {result['audit_trail']['compliance_status']}")
    
    print(f"\nOutput Files Generated:")
    for file_type, file_path in result['output_files'].items():
        if file_path:
            print(f"  ✓ {file_type}: {file_path}")
    
    print("\n" + "="*80)
    print("✅ Orchestration with Audit Logging Complete!")
    print("="*80)
