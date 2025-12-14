def route_case(judgement, radar):
    if judgement == "UNCERTAIN":
        return {
            "to_4v10": True,
            "reason": "Needs expert reasoning"
        }

    return {
        "to_4v10": False,
        "reason": "Phase01 handled"
    }
