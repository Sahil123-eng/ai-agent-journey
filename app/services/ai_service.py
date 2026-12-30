import os
import json

from google import genai
from dotenv import load_dotenv

from app.services.employee_tools import get_employees_by_technology

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

client = genai.Client(api_key=api_key)


# Define the employee search tool
employee_search_tool = {
    "type": "function",
    "name": "get_employees_by_technology",
    "description": "Search employees by their technology in the employee database.",
    "parameters": {
        "type": "object",
        "properties": {
            "technology": {
                "type": "string",
                "description": "Technology to search for, such as .NET, Angular or Python."
            }
        },
        "required": ["technology"]
    }
}


def ask_gemini(question: str, db):

    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        input=question,
        tools=[employee_search_tool]
    )

    while True:

        function_results = []

        for step in interaction.steps:

            if step.type == "function_call":

                if step.name == "get_employees_by_technology":

                    result = get_employees_by_technology(
                        db,
                        step.arguments["technology"]
                    )

                    function_results.append({
                        "type": "function_result",
                        "name": step.name,
                        "call_id": step.id,
                        "result": [
                            {
                                "type": "text",
                                "text": json.dumps(result)
                            }
                        ]
                    })

        if not function_results:
            return interaction.output_text

        interaction = client.interactions.create(
            model="gemini-3.8-flash",
            previous_interaction_id=interaction.id,
            input=function_results,
            tools=[employee_search_tool]
        )