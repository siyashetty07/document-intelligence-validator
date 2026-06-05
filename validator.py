from datetime import datetime


def parse_date(date_string):

    if not date_string:
        return None

    date_string = str(date_string).strip()

    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%d-%m-%Y",
        "%m-%d-%Y",
        "%d %b %Y",
        "%d %B %Y",
        "%d %b %y",
        "%d %B %y",
        "%b %d, %Y",
        "%b %d %Y",
        "%B %d %Y",
        "%b %d, %Y",
        "%B %d, %Y",
        "%Y/%m/%d"
    ]

    for fmt in formats:

        try:
            return datetime.strptime(
                date_string,
                fmt
            )

        except ValueError:
            continue

    return None


def get_name(fields):

    full_name = (
        fields.get("name")
        or fields.get("full_name")
        or fields.get("holder_name")
    )

    if full_name:
        return full_name

    given_names = fields.get("given_names")
    surname = fields.get("surname")

    if given_names or surname:

        return (
            f"{given_names or ''} "
            f"{surname or ''}"
        ).strip()

    return None


def get_institution(fields):

    return (
        fields.get("institution")
        or fields.get("university")
        or fields.get("college")
        or fields.get("school")
        or fields.get("organization")
        or fields.get("issuer")
    )


def check_expiry(fields, document_name):

    expiry_keys = [

        "date_of_expiry",
        "date_of_expiration",
        "expiration_date",
        "expiry_date",
        "valid_until",
        "expires_on"
    ]

    expiry = None

    for key in expiry_keys:

        if fields.get(key):

            expiry = fields.get(key)
            break

    if not expiry:

        return [
            "Missing expiry date"
        ]

    parsed = parse_date(expiry)

    if parsed is None:

        return [
            f"Invalid expiry date format: {expiry}"
        ]

    if parsed < datetime.now():

        return [
            f"{document_name} has expired"
        ]

    return []

def validate_residence_permit(data):

    errors = []

    fields = data.get("fields", {})

    permit_number = (
        fields.get("permit_number")
        or fields.get("residence_number")
        or fields.get("card_number")
    )

    if not permit_number:

        errors.append(
            "Missing permit number"
        )

    if not get_name(fields):

        errors.append(
            "Missing name"
        )

    errors.extend(
        check_expiry(
            fields,
            "Residence Permit"
        )
    )

    return errors

def validate_passport(data):

    errors = []

    fields = data.get("fields", {})

    passport_number = fields.get(
        "passport_number"
    )

    if not passport_number:

        errors.append(
            "Missing passport number"
        )

    if not get_name(fields):

        errors.append(
            "Missing passport holder name"
        )

    birth_date = (
        fields.get("date_of_birth")
        or fields.get("birth_date")
    )

    if birth_date:

        parsed = parse_date(
            birth_date
        )

        if parsed and parsed > datetime.now():

            errors.append(
                "Date of birth is in the future"
            )

    errors.extend(
        check_expiry(
            fields,
            "Passport"
        )
    )

    return errors


def validate_driving_license(data):

    errors = []

    fields = data.get("fields", {})

    if not fields.get("license_number"):

        errors.append(
            "Missing license number"
        )

    if not get_name(fields):

        errors.append(
            "Missing name"
        )

    errors.extend(
        check_expiry(
            fields,
            "Driving License"
        )
    )

    return errors


def validate_student_id(data):

    errors = []

    fields = data.get("fields", {})

    student_id = (
        fields.get("student_id")
        or fields.get("student_id_number")
        or fields.get("id_number")
    )

    if not student_id:

        errors.append(
            "Missing student ID number"
        )

    if not get_name(fields):

        errors.append(
            "Missing student name"
        )

    if not get_institution(fields):

        errors.append(
            "Missing institution"
        )

    errors.extend(
        check_expiry(
            fields,
            "Student ID"
        )
    )

    return errors


def validate_national_id(data):

    errors = []

    fields = data.get("fields", {})

    id_number = fields.get(
        "id_number"
    )

    if not id_number:

        errors.append(
            "Missing national ID number"
        )

    else:

        if len(str(id_number)) < 8:

            errors.append(
                "National ID number too short"
            )

    if not get_name(fields):

        errors.append(
            "Missing name"
        )

    errors.extend(
        check_expiry(
            fields,
            "National ID"
        )
    )

    return errors


def validate_document(data):

    document_type = (
        data.get("document_type", "")
        .lower()
        .strip()
    )

    print(
        f"\nDOCUMENT TYPE DETECTED: {document_type}"
    )

    if "passport" in document_type:

        return validate_passport(data)

    elif (
        "driving" in document_type
        or "driver" in document_type
        or "license" in document_type
        or "licence" in document_type
    ):

        return validate_driving_license(data)

    elif (
        "resident" in document_type
        or "residence" in document_type
        or "permit" in document_type
    ):

        return validate_residence_permit(data)

    elif "student" in document_type:

        return validate_student_id(data)

    elif (
        "national" in document_type
        or "identity card" in document_type
        or "id card" in document_type
    ):

        return validate_national_id(data)

    return [
        f"Unknown document type: {document_type}"
    ]