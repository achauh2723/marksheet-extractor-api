from dotenv import load_dotenv
import os
import json
import requests

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")


def structure_marksheet(text):

    prompt = f"""
    Extract structured marksheet data from OCR text.

    Return ONLY valid JSON.

    Extract the following fields:

    - candidate_name
    - father_name
    - mother_name
    - roll_no
    - registration_no
    - dob
    - exam_year
    - board_university
    - institution
    - overall_result
    - division
    - grade
    - issue_date
    - issue_place

    Subjects should be returned as an array.

    Each subject must contain:
    - subject_name
    - max_marks
    - obtained_marks
    - grade

    Every field must contain:
    - value
    - confidence

    Confidence must always be decimal format between 0 and 1.

    Example:
    {{
        "value": "Aryan Chauhan",
        "confidence": 0.95
    }}

    Confidence Rules:
    - 0.9 to 1.0 → clearly visible and confidently extracted
    - 0.7 to 0.89 → likely correct with small uncertainty
    - 0.5 to 0.69 → partially unclear OCR
    - below 0.5 → uncertain extraction

    Subjects format example:

    "subjects": [
        {{
            "subject_name": {{
                "value": "English",
                "confidence": 0.98
            }},
            "max_marks": {{
                "value": "100",
                "confidence": 0.99
            }},
            "obtained_marks": {{
                "value": "85",
                "confidence": 0.96
            }},
            "grade": {{
                "value": "A",
                "confidence": 0.91
            }}
        }}
    ]

    If any field is missing:
    - return empty string
    - keep confidence low like 0.2

    OCR TEXT:
    {text}
    """

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0
        }
    )

    try:

        ai_response = response.json()["choices"][0]["message"]["content"]

        ai_response = ai_response.replace("```json", "")
        ai_response = ai_response.replace("```", "")

        return json.loads(ai_response)

    except Exception as e:

        return {
            "error": str(e),
            "message": "Failed to structure marksheet data"
        }