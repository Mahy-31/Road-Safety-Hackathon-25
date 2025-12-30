import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask, jsonify
from nlp.text_processor import process_database
from llm.semantic_refiner import refine_features
from utils.query_builder import build_query
from utils.recommender import recommend_intervention
from llm.explanation_generator import generate_explanation

app = Flask(__name__)

@app.route("/api/recommendations", methods=["GET"])
def get_recommendations():
    data = process_database("data/GPT_Input_DB.json")
    results = []

    for item in data:
        refined_features = refine_features(item["features"])
        item["features"] = refined_features

        query = build_query(item)
        recommendation = recommend_intervention(query)
        explanation = generate_explanation(query, recommendation)

        results.append({
            "s_no": item["s_no"],
            "problem_summary": {
                "context": query["context"],
                "asset": query["asset_type"],
                "issue": query["problem_code"],
                "severity": query["severity"]
            },
            "recommendation": {
                "intervention": recommendation["intervention"],
                "priority": recommendation["priority"]
            },
            "explanation": explanation["explanation"],
            "reference": query["standards_ref"][0] if query["standards_ref"] else None
        })

    return jsonify({
        "status": "success",
        "results": results
    })

if __name__ == "__main__":
    app.run(debug=True)


'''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'''
