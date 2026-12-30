import json

from app.services.ai_service import client
import time
from google.genai import errors


def generate_code(requirement: str, technology: str, additional_requirements: str):

    prompt = f"""
You are an expert software architect and developer.

Generate a complete software project.

Requirement:
{requirement}

Technology:
{technology}

Additional Requirements:
{additional_requirements}

Return valid JSON only.

Use this exact structure:

{{
    "project_name": "student_management",
    "architecture": "Project architecture explanation",
    "folder_structure": "Project folder structure",
    "files": [
        {{
            "path": "app/main.py",
            "content": "from fastapi import FastAPI\\napp = FastAPI()"
        }},
        {{
            "path": "requirements.txt",
            "content": "fastapi\\nuvicorn"
        }}
    ],
    "explanation": "Code explanation",
    "setup_instructions": "Installation and execution steps"
}}

IMPORTANT:
1. Generate complete code for every file.
2. Include all required imports.
3. Use relative file paths.
4. Do not use Markdown code fences.
5. Return valid JSON.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    result = json.loads(response.text)

    return result