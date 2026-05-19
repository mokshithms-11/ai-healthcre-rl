import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Blueprint, request, jsonify
from services.recommendation import get_recommendation
from services.explanation import generate_explanation, generate_followup, predict_outcomes
from services.safety import apply_safety
from utils.state_encoder import encode_patient

patient_bp = Blueprint("patient", __name__)

@patient_bp.route("/recommend", methods=["POST"])
def recommend():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No input data provided"}), 400

        # Get RL recommendation
        result = get_recommendation(data)

        # Apply safety constraints
        safe_action, alerts = apply_safety(result["action"], data)

        # Generate outputs
        explanation = generate_explanation(safe_action, data)
        followup    = generate_followup(safe_action)
        outcomes    = predict_outcomes(safe_action)

        confidence_pct = round(result["confidence"] * 100, 1)
        needs_review   = confidence_pct < 70

        response = {
            "recommended_treatment": {
                "action_id":              safe_action,
                "name":                   result["treatment_name"],
                "confidence_score":       f"{confidence_pct}%",
                "needs_physician_review": needs_review,
            },
            "alternative_treatments": result["alternatives"],
            "safety_alerts":          alerts,
            "explainability": {
                "rationale":   str(explanation),
                "key_factors": [
                    f"Temperature: {data.get('temperature', 'N/A')}°F",
                    f"WBC: {data.get('wbc', 'N/A')} cells/µL",
                    f"Glucose: {data.get('glucose', 'N/A')} mg/dL",
                    f"HbA1c: {data.get('hba1c', 'N/A')}%",
                    f"BP: {data.get('blood_pressure_systolic','N/A')}/{data.get('blood_pressure_diastolic','N/A')} mmHg",
                    f"Creatinine: {data.get('creatinine', 'N/A')} mg/dL",
                    f"SpO2: {data.get('spo2', 'N/A')}%",
                    f"Heart Rate: {data.get('heart_rate', 'N/A')} bpm",
                ],
            },
            "predicted_outcomes": outcomes,
            "follow_up_plan":     followup,
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@patient_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "API is running"})