def calculate_score(errors):

    score = 100

    penalties = {

        "expired": 60,
        "missing expiry date": 40,

        "missing passport number": 20,
        "missing passport holder name": 20,

        "missing student id number": 20,
        "missing institution": 20,

        "missing license number": 20,
        "missing name": 20,

        "invalid": 30,
        "blurry": 20,}


    for error in errors:

        lower = error.lower()

        for keyword, penalty in penalties.items():

            if keyword in lower:

                score -= penalty

    return max(score, 0)