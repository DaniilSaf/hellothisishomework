import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
from main import app, get_db
@pytest.fixture
def client():
    return TestClient(app)
@pytest.fixture
def mock_db():
    with patch("main.get_db") as mock_get_db:
        db = MagicMock()
        mock_get_db.return_value = db
        yield db