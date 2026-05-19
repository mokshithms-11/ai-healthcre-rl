def generate_explanation(action, patient_data=None):
    base = {
        0: "Patient vitals are within acceptable range. Rest and monitoring recommended.",
        1: "Fever or mild infection detected. Paracetamol recommended for symptom relief.",
        2: "Moderate fever with signs of infection. Combined medication therapy recommended.",
        3: "Critical condition detected. Immediate intensive treatment required.",
    }

    reasons = []
    if patient_data:
        temp    = float(patient_data.get("temperature", 0))
        wbc     = float(patient_data.get("wbc", 0))
        glucose = float(patient_data.get("glucose", 0))
        hba1c   = float(patient_data.get("hba1c", 0))
        bp_sys  = float(patient_data.get("blood_pressure_systolic", 0))
        creat   = float(patient_data.get("creatinine", 0))
        spo2    = float(patient_data.get("spo2", 100))
        hr      = float(patient_data.get("heart_rate", 0))

        # Fever
        if temp > 103.0:
            reasons.append(f"Critical fever: {temp}°F — urgent treatment needed")
        elif temp > 101.0:
            reasons.append(f"High fever: {temp}°F — Paracetamol indicated")
        elif temp > 99.0:
            reasons.append(f"Low-grade fever: {temp}°F — rest and monitoring")

        # WBC
        if wbc > 14000:
            reasons.append(f"Severely elevated WBC: {wbc} — serious infection suspected")
        elif wbc > 11000:
            reasons.append(f"Elevated WBC: {wbc} — possible infection")

        # Glucose
        if glucose > 200:
            reasons.append(f"Critically high glucose: {glucose} mg/dL")
        elif glucose > 140:
            reasons.append(f"Elevated glucose: {glucose} mg/dL")

        # HbA1c
        if hba1c > 8.0:
            reasons.append(f"HbA1c critically high: {hba1c}%")
        elif hba1c > 6.5:
            reasons.append(f"HbA1c above normal: {hba1c}%")

        # BP
        if bp_sys > 140:
            reasons.append(f"High systolic BP: {bp_sys} mmHg")

        # Creatinine
        if creat > 1.5:
            reasons.append(f"Elevated creatinine: {creat} — kidney function monitored")

        # SpO2
        if spo2 < 94:
            reasons.append(f"Low SpO2: {spo2}% — respiratory concern")

        # Heart rate
        if hr > 100:
            reasons.append(f"Elevated heart rate: {hr} bpm — possible tachycardia")

        # Allergies
        if patient_data.get("has_allergies"):
            reasons.append("Known allergies factored into treatment selection")

        if patient_data.get("has_drug_reactions"):
            reasons.append("Prior drug reactions considered for safety")

    explanation = base.get(action, "Recommendation based on patient state.")
    if reasons:
        explanation += " Key findings: " + "; ".join(reasons) + "."

    return explanation


def generate_followup(action):
    plans = {
        0: {
            "next_checkup": "1 week (if fever persists)",
            "lab_tests":    ["CBC", "Fasting glucose"],
            "lifestyle":    ["Rest at home", "Stay hydrated", "Monitor temperature"],
        },
        1: {
            "next_checkup": "3 days",
            "lab_tests":    ["CBC", "WBC count", "CRP (inflammation marker)"],
            "lifestyle":    ["Take Paracetamol 500mg every 6 hrs", "Rest", "Drink plenty of fluids", "Avoid cold exposure"],
        },
        2: {
            "next_checkup": "2 days",
            "lab_tests":    ["CBC", "WBC", "CRP", "Blood culture", "Creatinine"],
            "lifestyle":    ["Complete antibiotic course", "Bed rest", "Monitor fever every 4 hrs", "No alcohol"],
        },
        3: {
            "next_checkup": "Immediate hospital admission",
            "lab_tests":    ["Full blood panel", "Blood culture", "Chest X-ray", "ECG", "Creatinine", "Electrolytes"],
            "lifestyle":    ["Hospital monitoring required", "IV fluids", "Complete bed rest", "No self-medication"],
        },
    }
    return plans.get(action, {})


def predict_outcomes(action):
    outcomes = {
        0: {
            "expected_temperature_drop": "1–2°F in 24 hrs with rest",
            "expected_recovery_time":    "2–4 days",
            "readmission_risk":          "Low (5%)",
            "recovery_time":             "2–4 days",
        },
        1: {
            "expected_temperature_drop": "2–3°F within 2–4 hours",
            "expected_recovery_time":    "3–5 days with Paracetamol",
            "readmission_risk":          "Low (10%)",
            "recovery_time":             "3–5 days",
        },
        2: {
            "expected_temperature_drop": "3–4°F within 4–6 hours",
            "expected_recovery_time":    "5–7 days with antibiotics",
            "readmission_risk":          "Moderate (20%)",
            "recovery_time":             "5–7 days",
        },
        3: {
            "expected_temperature_drop": "Monitored in hospital",
            "expected_recovery_time":    "7–14 days intensive care",
            "readmission_risk":          "High without treatment (50%)",
            "recovery_time":             "7–14 days",
        },
    }
    return outcomes.get(action, {})