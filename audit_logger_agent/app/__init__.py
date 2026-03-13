"""
Flask Application Factory
Place this in: app/__init__.py
"""

from flask import Flask
from flask_cors import CORS
from config import config


def create_app(config_name='development'):
    """
    Create and configure Flask application
    
    Args:
        config_name: Configuration name (development, production, testing)
        
    Returns:
        Flask application instance
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Enable CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": ["localhost", "127.0.0.1", "0.0.0.0"],
            "methods": ["GET", "POST", "PUT", "DELETE"],
            "allow_headers": ["Content-Type", "X-API-Key"]
        }
    })
    
    # Register blueprints
    from app.routes import api_bp, web_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(web_bp, url_prefix='')
    
    @app.route('/health')
    def health_check():
        """Health check endpoint"""
        return {'status': 'healthy', 'service': 'Audit Logger Agent'}, 200
    
    return app
