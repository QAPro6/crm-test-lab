import os
import pytest
from dotenv import load_dotenv

load_dotenv('.env.test')

@pytest.fixture(scope='session')
def base_url():
    return os.getenv('BASE_URL').rstrip('/')

@pytest.fixture(scope='session')
def api_headers():
    return {
        'Authorization': f"Bearer {os.getenv('API_KEY')}",
        'Content-Type': 'application/json'
    }

@pytest.fixture()
def test_context():
    return {'created_ids': []}