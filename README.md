# Document Intelligence Validator

AI-powered document extraction, validation, and risk scoring system for passports, licenses, IDs, and residence permits.

## Features

- Automatic document type detection
- OCR text extraction using Azure OpenAI Vision
- Structured field extraction
- Expiry validation
- Missing field detection
- Risk scoring engine
- Accept / Manual Review / Reject decisions

## Supported Documents

- Passports
- Driving Licenses
- Student IDs
- National IDs
- Residence Permits

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Update `config.py` with your Azure OpenAI credentials:

```python
AZURE_ENDPOINT = "YOUR_ENDPOINT"
API_VERSION = "YOUR_API_VERSION"
DEPLOYMENT_NAME = "YOUR_DEPLOYMENT"
API_KEY = "YOUR_API_KEY"
```

## Usage

Place document images in the `documents` folder and run:

```bash
python app.py
```

## Sample Output

```text
Decision: accept
Score: 100
Validation Passed
```

## Scope

This project focuses on document OCR, data extraction, and validation.

It does not verify document authenticity or detect sophisticated document forgery.
