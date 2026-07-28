import pytest
from app.tasks import process_notification
from app.channels import desktop, email, telegram, slack
from unittest.mock import patch

@patch('app.channels.desktop.send_desktop')
def test_process_desktop(mock_desktop):
    data = {"title": "T", "message": "M", "channels": ["desktop"]}
    process_notification(data)
    mock_desktop.assert_called_once_with("T", "M", None, None)

@patch('app.channels.email.send_email')
def test_process_email(mock_email):
    data = {"title": "T", "message": "M", "channels": ["email"], "recipient": "a@b.com"}
    process_notification(data)
    mock_email.assert_called_once_with("a@b.com", "T", "M")