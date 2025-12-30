def build_query(item):
    features = item["features"]

    query = {
        "context": None,
        "asset_type": None,
        "problem_code": None,
        "severity": None,
        "standards_ref": []
    }

    # Context mapping
    if item.get("category"):
        query["context"] = item["category"].lower().replace(" ", "_")

    # Asset mapping
    query["asset_type"] = features.get("asset")

    # Problem code mapping (VERY IMPORTANT)
    ISSUE_TO_CODE = {
        "asset_damage": "SIGN_DAMAGED",
        "asset_missing": "SIGN_MISSING",
        "visibility_issue": "SIGN_VISIBILITY_ISSUE"
    }

    issue = features.get("issue_type")
    if issue in ISSUE_TO_CODE:
        query["problem_code"] = ISSUE_TO_CODE[issue]

    # Severity logic (simple & explainable)
    if issue == "asset_missing":
        query["severity"] = "high"
    elif issue == "asset_damage":
        query["severity"] = "medium"
    else:
        query["severity"] = "low"

    # Standards reference
    if item.get("reference"):
        query["standards_ref"].append(item["reference"])

    return query