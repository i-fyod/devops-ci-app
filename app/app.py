"""Flask service with an isolated application factory."""
from flask import Flask, jsonify


def create_app():
    """Create a fresh app for production or an isolated test client."""
    application = Flask(__name__)

    @application.get('/')
    def index():
        """Return the complete public service contract."""
        return jsonify(service='devops-ci-app', version='1.1.0-fedorov', status='running')

    @application.get('/health')
    def health():
        """Return the health contract used by CI and deployment checks."""
        return jsonify(status='ok')

    return application


app = create_app()
