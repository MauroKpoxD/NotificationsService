import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.config import settings
from unittest.mock import patch, MagicMock

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def valid_headers():
    return {"X-API-Key": settings.API_KEY}

@pytest.fixture(autouse=True)
def mock_redis_queue():
    with patch('app.tasks.queue') as mock_queue:
        mock_job = MagicMock()
        mock_queue.enqueue.return_value = mock_job
        yield mock_queue