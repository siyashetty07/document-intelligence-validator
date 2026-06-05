import json
import os
from datetime import datetime
from scoring import calculate_score
from decision import get_decision
from extractor import extract_document
from validator import validate_document

PASSPORT_FOLDER = "documents"
OUTPUT_FOLDER = "outputs"

for file in os.listdir(PASSPORT_FOLDER):

    if file.lower().endswith((".jpg", ".jpeg", ".png")):

        image_path = os.path.join(
            PASSPORT_FOLDER,
            file
        )

        print(f"\nProcessing {file}...")

        result = extract_document(image_path)

        try:

            data = json.loads(result)

            document_type = data.get("document_type")

            errors = []

            document_type = data.get("document_type", "")

            errors = validate_document(data)
            score = calculate_score(errors)

            decision = get_decision(score)

            print(f"\nDecision: {decision}")
            print(f"Score: {score}")
            if errors:

                print("\nVALIDATION ERRORS:")

                for error in errors:
                    print(f"- {error}")

            else:

                print("\nValidation Passed")

            filename = os.path.join(
                OUTPUT_FOLDER,
                f"{os.path.splitext(file)[0]}_"
                f"{datetime.now():%Y%m%d_%H%M%S}.json"
            )

            with open(filename, "w") as f:
                json.dump(data, f, indent=4)

            print(f"Saved: {filename}")

        except json.JSONDecodeError:

            print(f"\nFailed to process {file}")
            print(result)