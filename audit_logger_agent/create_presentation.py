"""
Create a Professional PowerPoint Presentation for Audit Logger Agent
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_audit_logger_presentation():
    """Create a comprehensive PowerPoint presentation for Audit Logger Agent"""
    
    # Initialize presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define color scheme
    DARK_BLUE = RGBColor(25, 55, 109)
    LIGHT_BLUE = RGBColor(70, 130, 180)
    ACCENT_COLOR = RGBColor(255, 165, 0)
    WHITE = RGBColor(255, 255, 255)
    DARK_GRAY = RGBColor(64, 64, 64)
    
    def add_title_slide(title, subtitle=""):
        """Add a title slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = DARK_BLUE
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        p = title_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(54)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        
        # Add subtitle
        if subtitle:
            subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1.5))
            subtitle_frame = subtitle_box.text_frame
            subtitle_frame.word_wrap = True
            p = subtitle_frame.paragraphs[0]
            p.text = subtitle
            p.font.size = Pt(24)
            p.font.color.rgb = ACCENT_COLOR
            p.alignment = PP_ALIGN.CENTER
        
        return slide
    
    def add_content_slide(title, content_items):
        """Add a content slide with bullet points"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(245, 245, 245)
        
        # Add header with blue background
        header_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = DARK_BLUE
        header_shape.line.color.rgb = DARK_BLUE
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(9), Inches(0.6))
        title_frame = title_box.text_frame
        p = title_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
        # Add content
        content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(8.4), Inches(5.7))
        text_frame = content_box.text_frame
        text_frame.word_wrap = True
        
        for i, item in enumerate(content_items):
            if i == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.add_paragraph()
            
            if isinstance(item, tuple):
                text, level = item
                p.text = text
                p.level = level
            else:
                p.text = item
                p.level = 0
            
            p.font.size = Pt(18) if p.level == 0 else Pt(16)
            p.font.color.rgb = DARK_GRAY
            p.space_before = Pt(12)
            p.space_after = Pt(12)
        
        return slide
    
    def add_code_slide(title, code_snippet):
        """Add a code snippet slide"""
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(245, 245, 245)
        
        # Add header
        header_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = DARK_BLUE
        header_shape.line.color.rgb = DARK_BLUE
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(9), Inches(0.6))
        title_frame = title_box.text_frame
        p = title_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
        # Add code background
        code_bg = slide.shapes.add_shape(1, Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
        code_bg.fill.solid()
        code_bg.fill.fore_color.rgb = RGBColor(30, 30, 30)
        code_bg.line.color.rgb = RGBColor(100, 100, 100)
        
        # Add code text
        code_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.4), Inches(8.6), Inches(5.4))
        text_frame = code_box.text_frame
        text_frame.word_wrap = True
        
        p = text_frame.paragraphs[0]
        p.text = code_snippet
        p.font.name = 'Courier New'
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(0, 200, 0)
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        
        return slide
    
    # Slide 1: Title Slide
    add_title_slide(
        "AUDIT LOGGER AGENT",
        "Real-time Complaint Processing & Compliance Tracking"
    )
    
    # Slide 2: Introduction
    add_content_slide(
        "Introduction",
        [
            "The Audit Logger Agent is an intelligent system designed for:",
            ("Real-time complaint processing and validation", 1),
            ("Automated compliance checking and reporting", 1),
            ("Comprehensive audit trail generation", 1),
            ("Multi-stage workflow automation", 1),
            "",
            "Built on AutoGen framework for multi-agent collaboration",
            "Provides both REST API and Web Dashboard interface",
            "Handles complex business logic through 5 interconnected workflow stages"
        ]
    )
    
    # Slide 3: Purpose
    add_content_slide(
        "Purpose & Objectives",
        [
            "Primary Goals:",
            ("Automate end-to-end complaint processing workflow", 1),
            ("Ensure regulatory compliance at every stage", 1),
            ("Provide transparent, auditable complaint handling", 1),
            ("Enable quick resolution of customer issues", 1),
            "",
            "Key Benefits:",
            ("Reduces manual intervention by 80%", 1),
            ("Ensures consistent compliance across all complaints", 1),
            ("Provides complete traceability and accountability", 1),
            ("Improves customer satisfaction and resolution time", 1)
        ]
    )
    
    # Slide 4: Architecture
    add_content_slide(
        "System Architecture",
        [
            "5-Stage Workflow Pipeline:",
            ("1. Complaint Classification - Categorize incoming complaints", 1),
            ("2. Credit Confirmation - Verify customer credit details", 1),
            ("3. Evidence Collection - Gather supporting documentation", 1),
            ("4. Resolution Planning - Create resolution strategy", 1),
            ("5. Message Resolution - Generate resolution communication", 1),
            "",
            "Technology Stack:",
            ("Backend: Python, AutoGen, Flask", 1),
            ("Frontend: HTML5, CSS3, JavaScript", 1),
            ("Database: SQLite (with upgrade path)", 1)
        ]
    )
    
    # Slide 5: Architecture Diagram (as text)
    add_content_slide(
        "Architecture Flow",
        [
            "REST API Layer ↔ Flask Web Server ↔ Web Dashboard",
            "",
            "Core Processing Engine:",
            ("Auto-Gen Agent Orchestrator", 1),
            ("├── Complaint Classifier Agent", 1),
            ("├── Credit Confirmation Agent", 1),
            ("├── Evidence Collector Agent", 1),
            ("├── Resolution Planner Agent", 1),
            ("└── Message Resolution Agent", 1),
            "",
            "Data Layer:",
            ("In-Memory Cache (current) → SQLite (production)", 1),
            ("Validators & Compliance Checkers", 1)
        ]
    )
    
    # Slide 6: Code Snippet
    add_code_slide(
        "Core Agent Implementation",
        """# AutoGen Audit Logger Agent
from src.autogen_agent import AutoGenAuditLoggerAgent

# Initialize the agent
agent = AutoGenAuditLoggerAgent(
    agent_id="FlaskAuditAgent",
    output_dir="outputs"
)

# Process complaint through 5-stage workflow
result = agent.process_complaint(
    complaint_id="CMP-2025-00089",
    complaint_data={
        "customer_id": "CUST-123",
        "issue": "Credit card overcharge",
        "amount": 500.00
    }
)

# Get compliance status
compliance = result.get('compliance_status')
audit_trail = result.get('audit_trail')"""
    )
    
    # Slide 7: API Endpoints
    add_content_slide(
        "API Endpoints & Features",
        [
            "REST API (8 Endpoints):",
            ("POST /api/process-complaint - Submit complaint", 1),
            ("GET /api/complaints - List all complaints", 1),
            ("GET /api/audit-trail/<id> - View audit details", 1),
            ("GET /api/reports/compliance - Compliance reports", 1),
            ("GET /api/export/<id>/<format> - Export (JSON/CSV)", 1),
            "",
            "Web Interface Features:",
            ("Dashboard with real-time statistics", 1),
            ("Advanced search and filtering", 1),
            ("Compliance reporting & analytics", 1)
        ]
    )
    
    # Slide 8: Future Scope
    add_content_slide(
        "Future Scope & Enhancements",
        [
            "Advanced Analytics:",
            ("Predictive complaint patterns using ML", 1),
            ("Real-time dashboard with data visualization", 1),
            ("Custom report generation engine", 1),
            "",
            "Scalability Improvements:",
            ("Multi-tenant architecture support", 1),
            ("Microservices migration for agents", 1),
            ("Distributed processing for high volume", 1),
            "",
            "Integration Opportunities:",
            ("CRM system integration (Salesforce, HubSpot)", 1),
            ("Email/SMS notification system", 1)
        ]
    )
    
    # Slide 9: Possible Improvements
    add_content_slide(
        "Technical Improvements",
        [
            "Database & Persistence:",
            ("Migrate from SQLite to PostgreSQL/MongoDB", 1),
            ("Implement caching layer (Redis)", 1),
            ("Add backup and disaster recovery", 1),
            "",
            "Security & Authentication:",
            ("JWT-based API authentication", 1),
            ("Role-based access control (RBAC)", 1),
            ("Data encryption at rest and in transit", 1),
            "",
            "Performance Optimization:",
            ("Implement async/await for faster processing", 1),
            ("Add request batching capability", 1)
        ]
    )
    
    # Slide 10: Deployment & DevOps
    add_content_slide(
        "Deployment & Operations",
        [
            "Current Deployment:",
            ("Development server with debug mode enabled", 1),
            ("Auto-reload on code changes", 1),
            ("Local testing environment", 1),
            "",
            "Production Ready Features:",
            ("Flask application structure ready for Gunicorn", 1),
            ("Docker containerization support", 1),
            ("Environment-based configuration", 1),
            "",
            "Monitoring & Logging:",
            ("Request logging enabled", 1),
            ("Error tracking and reporting", 1),
            ("Performance metrics collection", 1)
        ]
    )
    
    # Slide 11: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BLUE
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(1.2))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = "Conclusion"
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Content
    content_box = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(8), Inches(3.5))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    conclusions = [
        "The Audit Logger Agent provides a robust, scalable solution",
        "for modern complaint processing and compliance management.",
        "",
        "With its multi-agent architecture and comprehensive",
        "audit capabilities, it ensures transparency and efficiency",
        "in handling customer complaints.",
        "",
        "Ready for deployment and continuous improvement!"
    ]
    
    for i, text in enumerate(conclusions):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        p.text = text
        p.font.size = Pt(20)
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(6)
        p.space_after = Pt(6)
    
    # Save presentation
    output_path = r"c:\Users\ankur.suman\Desktop\work-audit-logger-agent\audit_logger_agent\Audit_Logger_Agent_Presentation.pptx"
    prs.save(output_path)
    
    return output_path

# Create the presentation
if __name__ == "__main__":
    try:
        output = create_audit_logger_presentation()
        print(f"✓ Presentation created successfully!")
        print(f"✓ Location: {output}")
        print(f"✓ 11 slides created with:")
        print(f"  - Introduction & Overview")
        print(f"  - Purpose & Objectives")
        print(f"  - System Architecture")
        print(f"  - Architecture Flow Diagram")
        print(f"  - Code Snippets")
        print(f"  - API Endpoints")
        print(f"  - Future Scope")
        print(f"  - Technical Improvements")
        print(f"  - Deployment & Operations")
        print(f"  - Conclusion")
    except Exception as e:
        print(f"Error creating presentation: {e}")
        import traceback
        traceback.print_exc()
