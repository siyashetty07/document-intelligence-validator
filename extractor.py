import base64
from openai import AzureOpenAI
from config import (
    AZURE_ENDPOINT,
    API_VERSION,
    DEPLOYMENT_NAME,
    API_KEY
)

client = AzureOpenAI(
    api_version=API_VERSION,
    azure_endpoint=AZURE_ENDPOINT,
    api_key=API_KEY
)

def extract_document(image_path):

    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode()

    prompt = """
You are an advanced document extraction system.

Your job is to:

1. Determine document type.
2. Extract ALL visible text into ocr_text.
3. Populate fields using information found in the document.
4. Never leave a field null if the information exists in the OCR text.
5. Never invent information.
6. Use null only when information is genuinely absent.

Return ONLY valid JSON.

Structure:

{
    "document_type": "",
    "country": "",
    "ocr_text": "",
    "fields": {}
}

Document-specific extraction requirements:

Passport:
- passport_number
- surname
- given_names
- nationality
- date_of_birth
- place_of_birth
- sex
- date_of_issue
- date_of_expiration
- issuing_authority

Driving License:
- license_number
- surname
- given_names
- date_of_birth
- issue_date
- expiration_date
- address

Student ID:
- student_id_number
- name
- institution
- issue_date
- expiry_date
- date_of_birth

National ID:
- id_number
- name
- date_of_birth
- expiry_date

Normalize all dates to YYYY-MM-DD.

Examples:

14 JAN/JAN 2038 -> 2038-01-14
01 AUG/AOUT 1996 -> 1996-08-01

All extracted date fields must use YYYY-MM-DD format.

Important:
If a value exists in OCR text, it must be extracted into fields.

CRITICAL RULE:

The "fields" object must NEVER be empty.

If a field value is visible in OCR text, it MUST be extracted.

You are not allowed to leave fields empty when the information appears on the document.

Populate every applicable field for the detected document type.
"""
    response = client.chat.completions.create(
        model=DEPLOYMENT_NAME,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_data}"
                        }
                    }
                ]
            }
        ]
    )

    return response.choices[0].message.content