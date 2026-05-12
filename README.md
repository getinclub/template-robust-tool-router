# Robust Tool Router & Validator

## Objective
Giving LLMs access to tools is powerful, but LLMs are probabilistic. They frequently hallucinate tool names or fail to strictly follow JSON schema constraints (like passing the string `"$500"` instead of the float `500.0`).

If your application crashes every time the LLM makes a typo, your Agent will be brittle.

In this challenge, you will build a **Robust Tool Router** that intercepts the LLM's raw JSON output, attempts to autocorrect hallucinated tool names using string similarity, and strictly sanitizes parameter types before execution.

## Instructions
1. Open `router.py`.
2. Implement `validate_and_route_tool()`.
3. First, parse the raw JSON string into a Python dictionary.
4. **Auto-Correction**: Check if the requested `tool_name` exists in `AVAILABLE_TOOLS`. If it doesn't, use Python's built-in `difflib.get_close_matches()` to find the most similar valid tool. If a match is found, auto-correct the request. If no match is found, raise a `ValueError`.
5. **Sanitization**: Before calling `calculate_tax`, ensure the `amount` parameter is a valid `float`. If it's a string containing a `$`, strip it. If it's completely invalid (like `"five hundred"`), raise a `ValueError` explaining that it must be a float.
6. Execute the validated tool using the sanitized parameters and return the result.
7. Run tests using `pytest`.

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_router.py
```
