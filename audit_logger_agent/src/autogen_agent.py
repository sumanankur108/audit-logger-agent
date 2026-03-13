"""
AutoGen-based Audit Logger Agent

This module implements the Audit Logger Agent using the AutoGen framework,
enabling autonomous multi-agent collaboration in the complaint resolution workflow.
"""

import logging
import json
from typing import Any, Dict, List, Optional
from pathlib import Path

try:
    from autogen import AssistantAgent, UserProxyAgent, config_list_from_json
except ImportError:
    # Fallback if autogen is not installed
    AssistantAgent = None
    UserProxyAgent = None
    config_list_from_json = None

from src.audit_logger import AuditLoggerAgent


logger = logging.getLogger(__name__)


class AutoGenAuditLoggerAgent:
    """
    AutoGen-based Audit Logger Agent for autonomous audit trail management
    
    This agent can:
    1. Receive logs from other agents in the workflow
    2. Aggregate and validate audit entries
    3. Generate compliance reports
    4. Detect anomalies
    5. Communicate with orchestrator and other agents
    """
    
    def __init__(
        self,
        config_file: str = "config/OAI_CONFIG_LIST",
        agent_id: str = "AuditLoggerAgent",
        output_dir: str = "outputs"
    ):
        """
        Initialize AutoGen Audit Logger Agent
        
        Args:
            config_file: Path to OpenAI config file
            agent_id: Unique agent identifier
            output_dir: Directory for output files
        """
        self.agent_id = agent_id
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Initialize core audit logger
        self.audit_logger = AuditLoggerAgent(
            agent_id=f"ALA-{agent_id}",
            output_dir=str(self.output_dir)
        )
        
        # Initialize AutoGen agents if available
        self.autogen_available = AssistantAgent is not None
        if self.autogen_available:
            self._initialize_autogen_agents(config_file)
        else:
            logger.warning("AutoGen not installed. Running in standalone mode.")
            self.assistant_agent = None
            self.user_proxy = None
    
    def _initialize_autogen_agents(self, config_file: str) -> None:
        """Initialize AutoGen agents"""
        try:
            # Try to load config
            if Path(config_file).exists():
                config_list = config_list_from_json(config_file)
            else:
                logger.warning(f"Config file {config_file} not found")
                config_list = []
            
            # Create assistant agent
            self.assistant_agent = AssistantAgent(
                name="AuditLoggerAssistant",
                system_message=(
                    "You are an Audit Logger Agent responsible for maintaining comprehensive "
                    "audit trails in a complaint resolution workflow. Your responsibilities include:\n"
                    "1. Aggregating logs from all upstream agents (Classifier, Evidence Collector, "
                    "Remedy Planner, Credit Trigger, Customer Communicator)\n"
                    "2. Validating log completeness and data integrity\n"
                    "3. Checking compliance with regulations (GDPR, SOX)\n"
                    "4. Detecting anomalies and process gaps\n"
                    "5. Generating audit trails and compliance reports\n"
                    "Ensure all logging is immutable and transparent for compliance and continuous improvement."
                ),
                llm_config={"config_list": config_list} if config_list else False
            )
            
            # Create user proxy agent
            self.user_proxy = UserProxyAgent(
                name="AuditLoggerUser",
                human_input_mode="NEVER",
                max_consecutive_auto_reply=3,
                code_execution_config={"use_docker": False}
            )
            
            logger.info("AutoGen agents initialized successfully")
        
        except Exception as e:
            logger.error(f"Error initializing AutoGen agents: {e}")
            self.assistant_agent = None
            self.user_proxy = None
    
    def process_agent_output(
        self,
        agent_output: Dict[str, Any],
        source_agent: str,
        workflow_step: str
    ) -> Dict[str, Any]:
        """
        Process output from an upstream agent
        
        Args:
            agent_output: Output from the agent
            source_agent: ID of the source agent
            workflow_step: Current workflow step name
        
        Returns:
            Processing result
        """
        logger.info(f"Processing output from {source_agent} at step {workflow_step}")
        
        # Use core audit logger to process
        result = self.audit_logger.process_agent_output(
            agent_output=agent_output,
            workflow_step=workflow_step,
            agent_id=source_agent
        )
        
        return result
    
    def aggregate_workflow(
        self,
        complaint_id: str,
        agent_outputs: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Aggregate audit trail for complete workflow
        
        Args:
            complaint_id: Complaint identifier
            agent_outputs: List of outputs from all workflow agents
        
        Returns:
            Aggregated audit trail
        """
        logger.info(f"Aggregating workflow for complaint {complaint_id}")
        
        # Aggregate logs
        audit_trail = self.audit_logger.aggregate_workflow_logs(
            complaint_id=complaint_id,
            agent_outputs=agent_outputs
        )
        
        # Save outputs
        files_saved = self.audit_logger.save_audit_trail(complaint_id)
        audit_trail["files_saved"] = files_saved
        
        return audit_trail
    
    def get_compliance_report(
        self,
        complaint_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate compliance report
        
        Args:
            complaint_id: Optional complaint ID for focused report
        
        Returns:
            Compliance report
        """
        return self.audit_logger.generate_compliance_report(complaint_id)
    
    def get_anomalies(self) -> Dict[str, Any]:
        """
        Detect anomalies in audit logs
        
        Returns:
            Dictionary of detected anomalies
        """
        return self.audit_logger.detect_anomalies()
    
    def get_agent_summary(self) -> Dict[str, Any]:
        """
        Get agent activity summary
        
        Returns:
            Agent statistics
        """
        return self.audit_logger.get_agent_summary()
    
    def execute_autogen_workflow(
        self,
        complaint_id: str,
        agent_outputs: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Execute audit workflow using AutoGen agents (if available)
        
        Args:
            complaint_id: Complaint identifier
            agent_outputs: Outputs from upstream agents
        
        Returns:
            Workflow execution result
        """
        if not self.autogen_available or not self.assistant_agent:
            logger.warning("AutoGen not available, using standalone mode")
            return self.aggregate_workflow(complaint_id, agent_outputs)
        
        try:
            # Prepare message for assistant
            message = self._prepare_audit_message(complaint_id, agent_outputs)
            
            # Send to assistant
            logger.info(f"Sending audit request to AutoGen assistant for {complaint_id}")
            self.user_proxy.initiate_chat(
                self.assistant_agent,
                message=message
            )
            
            # Get result from core audit logger
            result = self.aggregate_workflow(complaint_id, agent_outputs)
            result["autogen_executed"] = True
            
            return result
        
        except Exception as e:
            logger.error(f"Error in AutoGen workflow: {e}")
            return {
                "status": "error",
                "error": str(e),
                "complaint_id": complaint_id
            }
    
    def _prepare_audit_message(
        self,
        complaint_id: str,
        agent_outputs: List[Dict[str, Any]]
    ) -> str:
        """Prepare audit request message for AutoGen"""
        return f"""
Please audit and log the following complaint resolution workflow:

Complaint ID: {complaint_id}

Agent Outputs:
{json.dumps(agent_outputs, indent=2)}

Tasks:
1. Validate all log entries for completeness and accuracy
2. Check compliance with GDPR and SOX requirements
3. Detect any anomalies or missing workflow steps
4. Generate a comprehensive audit trail
5. Provide a compliance summary

Please process this workflow and generate the audit trail.
"""
    
    def export_audit_data(
        self,
        complaint_id: str,
        format: str = "both"
    ) -> Dict[str, str]:
        """
        Export audit data in specified format
        
        Args:
            complaint_id: Complaint identifier
            format: "json", "csv", or "both"
        
        Returns:
            Dictionary with file paths
        """
        if format == "json":
            audit_json = self.audit_logger.generate_audit_trail_json(complaint_id)
            file_path = self.output_dir / f"audit_trail_{complaint_id}.json"
            with open(file_path, 'w') as f:
                json.dump(audit_json, f, indent=2)
            return {"json_file": str(file_path)}
        
        elif format == "csv":
            csv_rows = self.audit_logger.generate_audit_index_csv(complaint_id)
            if csv_rows:
                import csv
                file_path = self.output_dir / f"audit_index_{complaint_id}.csv"
                with open(file_path, 'w', newline='') as f:
                    writer = csv.DictWriter(f, fieldnames=csv_rows[0].keys())
                    writer.writeheader()
                    writer.writerows(csv_rows)
                return {"csv_file": str(file_path)}
            return {"csv_file": None}
        
        else:  # both
            result = {}
            result.update(self.export_audit_data(complaint_id, "json"))
            result.update(self.export_audit_data(complaint_id, "csv"))
            return result
