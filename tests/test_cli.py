"""Test for cli.py - minimal version"""
import pytest
from unittest.mock import Mock, patch
from openai import OpenAIError
from ai_agent_app.cli import call_openai, DEFAULT_MODEL


def test_call_openai_success():
    """Test successful API call."""
    with patch("ai_agent_app.cli.client") as mock_client:
        # Setup mock response
        mock_response = Mock()
        mock_response.output_text = "Test response"
        mock_client.responses.create.return_value = mock_response

        # Call function
        messages = [{"role": "user", "content": "Hello"}]
        result = call_openai(messages)

        # Verify
        assert result == "Test response"
        mock_client.responses.create.assert_called_once_with(
            model=DEFAULT_MODEL, input=messages
        )


def test_call_openai_error():
    """Test API call with OpenAI error."""
    with patch("ai_agent_app.cli.client") as mock_client:
        # Setup mock to raise error
        mock_client.responses.create.side_effect = OpenAIError("API Error")

        # Call function and expect error
        messages = [{"role": "user", "content": "Hello"}]
        with pytest.raises(OpenAIError):
            call_openai(messages)
