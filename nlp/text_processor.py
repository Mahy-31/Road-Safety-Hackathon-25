import json
import spacy

nlp = spacy.load("en_core_web_sm")

ISSUE_KEYWORDS = {
    "damaged": "asset_damage",
    "missing": "asset_missing",
    "faded": "visibility_issue"
}

ASSETS = [
    "stop sign",
    "give way sign",
    "speed limit sign"
]

def extract_features(text):
    text = text.lower()

    features = {
        "issue_type": None,
        "asset": None
    }

    for word, label in ISSUE_KEYWORDS.items():
        if word in text:
            features["issue_type"] = label

    for asset in ASSETS:
        if asset in text:
            features["asset"] = asset

    return features

def process_database(db_path):
    with open(db_path, "r", encoding="utf-8") as f:
        rows = json.load(f)

    output = []

    for row in rows:
        combined_text = f"""
        {row.get('problem','')}
        {row.get('type','')}
        {row.get('data','')}
        {row.get('clause','')}
        """

        features = extract_features(combined_text)

        output.append({
            "s_no": row.get("S. No."),
            "features": features
        })

    return output
