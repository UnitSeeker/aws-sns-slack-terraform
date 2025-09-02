"""Shared pytest fixtures and configuration."""

import json
import os
import tempfile
from unittest.mock import Mock

import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield tmp_dir


@pytest.fixture
def mock_env_vars():
    """Mock environment variables used by the lambda function."""
    return {
        'WEBHOOK_URL': 'https://hooks.slack.com/services/test/webhook',
        'CHANNEL_MAP': 'eyJwcm9kdWN0aW9uLW5vdGljZXMiOiAiI2dlbmVyYWwifQ==',  # base64 for {"production-notices": "#general"}
        'DEFAULT_USERNAME': 'AWS Lambda Test',
        'DEFAULT_CHANNEL': '#test-channel',
        'DEFAULT_EMOJI': ':test:',
        'USERNAME_PREFIX': 'Test-'
    }


@pytest.fixture
def sample_sns_event():
    """Sample SNS event for testing."""
    return {
        "Records": [{
            "EventVersion": "1.0",
            "EventSubscriptionArn": "arn:aws:sns:EXAMPLE",
            "EventSource": "aws:sns",
            "Sns": {
                "SignatureVersion": "1",
                "Timestamp": "1970-01-01T00:00:00.000Z",
                "Signature": "EXAMPLE",
                "SigningCertUrl": "EXAMPLE",
                "MessageId": "95df01b4-ee98-5cb9-9903-4c221d41eb5e",
                "Message": json.dumps({
                    "AlarmName": "test-alarm",
                    "AlarmDescription": "Test alarm description",
                    "AWSAccountId": "123456789012",
                    "NewStateValue": "OK",
                    "NewStateReason": "Test reason",
                    "StateChangeTime": "2015-11-09T21:19:43.454+0000",
                    "Region": "US - N. Virginia",
                    "OldStateValue": "ALARM"
                }),
                "MessageAttributes": {},
                "Type": "Notification",
                "UnsubscribeUrl": "EXAMPLE",
                "TopicArn": "arn:aws:sns:us-east-1:123456789012:production-notices",
                "Subject": "OK: test-alarm"
            }
        }]
    }


@pytest.fixture
def mock_lambda_context():
    """Mock AWS Lambda context."""
    context = Mock()
    context.function_name = "test-function"
    context.function_version = "1"
    context.invoked_function_arn = "arn:aws:lambda:us-east-1:123456789012:function:test-function"
    context.memory_limit_in_mb = 128
    context.remaining_time_in_millis = lambda: 30000
    context.aws_request_id = "test-request-id"
    context.log_group_name = "/aws/lambda/test-function"
    context.log_stream_name = "2021/01/01/[$LATEST]test-stream"
    return context


@pytest.fixture
def mock_requests_post(mocker):
    """Mock requests.post to avoid actual HTTP calls in tests."""
    mock_response = Mock()
    mock_response.status_code = 200
    return mocker.patch('requests.post', return_value=mock_response)