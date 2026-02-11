import pytest
from unittest.mock import patch
from app import create_app

@pytest.fixture
def app():
    # Mock the DB pool init to avoid actual connection attempts
    with patch('app.dao.base_dao.BaseDAO.init_pool'):
        app = create_app({'TESTING': True})
        yield app

@pytest.fixture
def client(app):
    return app.test_client()

def test_health(client):
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json == {'status': 'ok'}

@patch('app.services.analytics_service.AnalyticsService.get_sales_by_region')
def test_sales_by_region(mock_get_sales, client):
    mock_get_sales.return_value = [{'region': 'North America', 'total_sales': 1000}]
    response = client.get('/api/analytics/sales-by-region')
    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]['region'] == 'North America'
    assert response.json[0]['total_sales'] == 1000

@patch('app.services.analytics_service.AnalyticsService.get_sales_by_category')
def test_sales_by_category(mock_get_sales, client):
    mock_get_sales.return_value = [{'category': 'Electronics', 'total_sales': 5000}]
    response = client.get('/api/analytics/sales-by-category')
    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]['category'] == 'Electronics'

@patch('app.services.ingestion_service.IngestionService.generate_mock_data')
def test_ingest_data(mock_ingest, client):
    mock_ingest.return_value = 1000
    response = client.post('/api/ingest')
    assert response.status_code == 201
    assert 'Successfully ingested 1000 records' in response.json['message']
