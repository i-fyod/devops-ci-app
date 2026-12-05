"""Contract tests with a separate factory-created app for each test."""
import pytest
from app import create_app


@pytest.fixture(name='client')
def client_fixture():
    """Yield an isolated client configured for testing."""
    application = create_app()
    application.config['TESTING'] = True
    with application.test_client() as client:
        yield client


def test_index(client):
    """The home endpoint returns every required contract field."""
    response = client.get('/')
    assert response.status_code == 200
    assert response.get_json() == {
        'service': 'devops-ci-app',
        'version': '1.1.0-fedorov',
        'status': 'running',
    }


def test_health(client):
    """Health must be HTTP200 with exactly status ok."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}


def test_unknown_route(client):
    """An unknown route must not look healthy."""
    assert client.get('/missing').status_code == 404
