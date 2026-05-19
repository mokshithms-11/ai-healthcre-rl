GENDER_MAP = {"male": 0, "female": 1, "other": 2}
SMOKING_MAP = {"never": 0, "former": 1, "current": 2}
ALCOHOL_MAP = {"none": 0, "light": 1, "moderate": 2, "heavy": 3}
ACTIVITY_MAP = {"sedentary": 0, "light": 1, "moderate": 2, "active": 3}

def encode_patient(data):
    demographics = [
        float(data.get("age", 40)),
        float(GENDER_MAP.get(data.get("gender", "male"), 0)),
        float(data.get("weight", 70)),
        float(data.get("height", 170)),
        float(data.get("bmi", 25)),
        float(SMOKING_MAP.get(data.get("smoking", "never"), 0)),
        float(ALCOHOL_MAP.get(data.get("alcohol", "none"), 0)),
        float(ACTIVITY_MAP.get(data.get("activity_level", "moderate"), 2)),
    ]

    history = [
        float(data.get("num_past_diagnoses", 0)),
        float(data.get("num_past_treatments", 0)),
        float(1 if data.get("has_allergies", False) else 0),
        float(1 if data.get("has_drug_reactions", False) else 0),
        float(data.get("num_family_conditions", 0)),
    ]

    vitals = [
        float(data.get("heart_rate", 72)),
        float(data.get("blood_pressure_systolic", 120)),
        float(data.get("blood_pressure_diastolic", 80)),
        float(data.get("spo2", 98)),
        float(data.get("temperature", 98.6)),
        float(data.get("respiratory_rate", 16)),
    ]

    labs = [
        float(data.get("glucose", 100)),
        float(data.get("hba1c", 5.5)),
        float(data.get("creatinine", 1.0)),
        float(data.get("liver_enzyme_alt", 25)),
        float(data.get("hemoglobin", 14)),
        float(data.get("wbc", 7000)),
    ]

    medications = [
        float(data.get("num_active_medications", 0)),
        float(data.get("num_otc_drugs", 0)),
        float(data.get("avg_medication_duration_days", 0)),
    ]

    return tuple(demographics + history + vitals + labs + medications)