import pytest
from router import validate_and_route_tool

def test_valid_tool_call():
    response = '{"tool_name": "search_kb", "parameters": {"query": "password reset"}}'
    result = validate_and_route_tool(response)
    assert result == "Results for password reset"

def test_autocorrect_tool_name():
    # The LLM hallucinated 'calculate_taxx' instead of 'calculate_tax'
    # difflib should catch this and autocorrect it.
    response = '{"tool_name": "calculate_taxx", "parameters": {"amount": 100.0}}'
    result = validate_and_route_tool(response)
    assert result == 20.0, "Failed to autocorrect the tool name using difflib"

def test_type_error_correction():
    # LLM passed a string with a dollar sign
    response = '{"tool_name": "calculate_tax", "parameters": {"amount": "$500"}}'
    result = validate_and_route_tool(response)
    assert result == 100.0, "Failed to strip '$' and cast to float"

def test_invalid_type_raises_error():
    # LLM passed complete garbage
    response = '{"tool_name": "calculate_tax", "parameters": {"amount": "five hundred"}}'
    with pytest.raises(ValueError) as excinfo:
        validate_and_route_tool(response)
    assert "float" in str(excinfo.value).lower(), "Did not raise a descriptive ValueError when float casting fails"

def test_completely_invalid_tool():
    # A tool that is too far to autocorrect
    response = '{"tool_name": "make_me_a_sandwich", "parameters": {}}'
    with pytest.raises(ValueError):
        validate_and_route_tool(response)
