def get_decision(score):

    if score >= 80:
        return "accept"

    if score >= 50:
        return "manual_review"

    return "reject"