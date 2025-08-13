# app.py
import os
import logging
from flask import Flask
from dotenv import load_dotenv
from app.api import api_bp
from app.worker import start_worker_thread, start_scheduler_thread

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("logs/whatsapp_api.log")
    ]
)
logger = logging.getLogger(__name__)

def create_app():
    """Create and configure the Flask application"""
    app = Flask(__name__)
    
    # Register blueprints
    app.register_blueprint(api_bp)
    
    return app

if __name__ == "__main__":
    # Create Flask app
    app = create_app()
    
    # Start worker and scheduler threads
    worker_thread = start_worker_thread()
    scheduler_thread = start_scheduler_thread()
    
    # Start Flask app
    port = int(os.getenv("PORT", 5000))
    logger.info(f"Starting WhatsApp API on port {port}")
    app.run(host="0.0.0.0", port=port)