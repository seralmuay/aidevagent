"""Handle AI responses and function calls."""

import re
from google.genai import types


def clean_response(text):
    """Remove tool outputs and code blocks from AI response."""
    # Simple patterns to clean up the response
    patterns = [
        r'```tool_outputs.*?```',  # Tool output blocks
        r'```python\n.*?```',      # Python code blocks  
        r'\{[^}]*"result"[^}]*\}',  # Tool response JSON
        r'\{[^}]*\{[^}]*\}[^}]*\}',  # Nested JSON
        r'\n\s*\n',               # Multiple newlines
    ]
    
    for pattern in patterns:
        text = re.sub(pattern, '', text, flags=re.DOTALL)
    
    return text.strip()


def has_function_calls(response):
    """Check if response contains any function calls."""
    if not hasattr(response, 'candidates') or not response.candidates:
        return False
    
    for candidate in response.candidates:
        if hasattr(candidate, 'content') and hasattr(candidate.content, 'parts'):
            for part in candidate.content.parts:
                if hasattr(part, 'function_call') and part.function_call:
                    return True
    return False


def extract_text(response):
    """Extract text from AI response."""
    if not hasattr(response, 'candidates') or not response.candidates:
        return response.text if hasattr(response, 'text') else ""
    
    text_parts = []
    for candidate in response.candidates:
        if hasattr(candidate, 'content') and hasattr(candidate.content, 'parts'):
            for part in candidate.content.parts:
                if hasattr(part, 'text') and part.text:
                    text_parts.append(part.text)
    
    return ''.join(text_parts)


def extract_function_calls(response):
    """Extract all function calls from AI response."""
    function_calls = []
    
    if hasattr(response, 'candidates') and response.candidates:
        for candidate in response.candidates:
            if hasattr(candidate, 'content') and hasattr(candidate.content, 'parts'):
                for part in candidate.content.parts:
                    if hasattr(part, 'function_call') and part.function_call:
                        function_calls.append(part.function_call)
    
    return function_calls
