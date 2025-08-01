import pytest
from unittest.mock import patch, Mock
from fastapi import HTTPException
from datetime import datetime, timezone

from user.domain.user import User as UserV0
from user.infra.db_models.user import User
from user.infra.repository.user_repo import UserRepository
from utils.db_utils import row_to_dict

@pytest.fixture
def mock_session_local():
    with patch("user.infra.repository.user_repo.SessionLocal", autospec=True) as mock_session:
        yield mock_session

def test_find_by_email_user_exists(mock_session_local):
    mock_user = User(
        id="01HX7T6Z7RZQK8C4YJV3F8R9JF",
        name="Test User",
        email="test@example.com",
        password="hashedpassword123",
        memo="테스트 메모",
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )

    mock_db = Mock()
    mock_db.query.return_value.filter.return_value.first.return_value = mock_user
    mock_session_local.return_value.__enter__.return_value = mock_db

    user_repository = UserRepository()

    result = user_repository.find_by_email("test@example.com")

    # dict 비교
    assert result.dict() == row_to_dict(mock_user)

def test_find_by_email_user_does_not_exists(mock_session_local):
    mock_db = Mock()
    mock_db.query.return_value.filter.return_value.first.return_value = None
    mock_session_local.return_value.__enter__.return_value = mock_db

    user_repository = UserRepository()

    with pytest.raises(HTTPException) as exc_info:
        user_repository.find_by_email("nonexistent@example.com")

    assert exc_info.value.status_code == 422
