from unittest.mock import Mock

from user_service import UserService


def test_greets_existing_user():
    database = Mock()
    database.find_user.return_value = {"name": "Ada"}
    service = UserService(database)

    result = service.get_greeting(1)

    assert result == "Hello, Ada"
    database.find_user.assert_called_once_with(1)


def test_user_not_found():
    database = Mock()
    database.find_user.return_value = None
    service = UserService(database)

    result = service.get_greeting(99)

    assert result == "User not found"
    database.find_user.assert_called_once_with(99)


def test_database_failure():
    database = Mock()
    database.find_user.side_effect = ConnectionError
    service = UserService(database)

    result = service.get_greeting(1)

    assert result == "Service unavailable"
    database.find_user.assert_called_once_with(1)