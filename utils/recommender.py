def recommend_intervention(query):
    """
    Input: query object from Step 4
    Output: intervention recommendation
    """

    # Rule base (your intelligence)
    RULES = {
        ("road_sign", "SIGN_DAMAGED", "stop_sign"): {
            "intervention": "Replace damaged STOP sign with IRC-compliant retroreflective sign",
            "priority": "medium",
            "justification_code": "SIGN_DAMAGED_STOP"
        },
        ("road_sign", "SIGN_MISSING", "stop_sign"): {
            "intervention": "Install STOP sign as per IRC standards",
            "priority": "high",
            "justification_code": "SIGN_MISSING_STOP"
        },
        ("road_sign", "SIGN_VISIBILITY_ISSUE", "speed_limit_sign"): {
            "intervention": "Improve visibility of speed limit sign using retroreflective material",
            "priority": "medium",
            "justification_code": "SIGN_VISIBILITY_SPEED"
        }
    }

    key = (
        query.get("context"),
        query.get("problem_code"),
        query.get("asset_type")
    )

    # Default fallback
    default_response = {
        "intervention": "Conduct detailed road safety audit for appropriate intervention",
        "priority": "low",
        "justification_code": "DEFAULT_AUDIT"
    }

    return RULES.get(key, default_response)
