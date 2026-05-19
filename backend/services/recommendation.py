from models.train import train_agent
from utils.state_encoder import encode_patient

print("🚀 Training RL Agent — please wait...")
agent = train_agent()
print("✅ Agent Ready")

TREATMENT_NAMES = {
    0:  "Monitoring & Rest — No medication needed",
    1:  "Paracetamol 500mg — Fever / Mild Pain Relief",
    2:  "Paracetamol 1000mg + Antibiotic — Moderate Infection",
    3:  "Metformin 500mg — Type 2 Diabetes (Mild)",
    4:  "Metformin 1000mg + Sitagliptin — Type 2 Diabetes (Moderate)",
    5:  "Insulin Therapy — Type 2 Diabetes (Severe)",
    6:  "Amlodipine 5mg — Hypertension (Mild)",
    7:  "Amlodipine + Losartan — Hypertension (Moderate)",
    8:  "IV Antihypertensive — Hypertensive Crisis",
    9:  "Salbutamol Inhaler — Asthma / Respiratory",
    10: "Intensive Care — Critical / Multi-organ",
}

ALTERNATIVES = {
    0: [
        {"rank": 1, "treatment": "Rest + hydration",                    "efficacy": 0.60, "safety": 0.99},
        {"rank": 2, "treatment": "Warm compress",                        "efficacy": 0.45, "safety": 1.00},
    ],
    1: [
        {"rank": 1, "treatment": "Paracetamol 500mg every 6 hours",     "efficacy": 0.85, "safety": 0.95},
        {"rank": 2, "treatment": "Ibuprofen 400mg (no stomach issues)",  "efficacy": 0.80, "safety": 0.88},
    ],
    2: [
        {"rank": 1, "treatment": "Paracetamol 1000mg + Amoxicillin",    "efficacy": 0.82, "safety": 0.80},
        {"rank": 2, "treatment": "Azithromycin 500mg",                   "efficacy": 0.78, "safety": 0.82},
    ],
    3: [
        {"rank": 1, "treatment": "Metformin 500mg daily",               "efficacy": 0.72, "safety": 0.92},
        {"rank": 2, "treatment": "Lifestyle + low-dose medication",      "efficacy": 0.65, "safety": 0.95},
    ],
    4: [
        {"rank": 1, "treatment": "Metformin + DPP-4 inhibitor",         "efficacy": 0.81, "safety": 0.82},
        {"rank": 2, "treatment": "SGLT2 inhibitor",                      "efficacy": 0.78, "safety": 0.84},
    ],
    5: [
        {"rank": 1, "treatment": "Basal insulin therapy",               "efficacy": 0.90, "safety": 0.72},
        {"rank": 2, "treatment": "Insulin + Metformin combo",            "efficacy": 0.88, "safety": 0.74},
    ],
    6: [
        {"rank": 1, "treatment": "Amlodipine 5mg daily",                "efficacy": 0.75, "safety": 0.92},
        {"rank": 2, "treatment": "Lifestyle changes + low-salt diet",    "efficacy": 0.60, "safety": 0.98},
    ],
    7: [
        {"rank": 1, "treatment": "Amlodipine + Losartan combo",         "efficacy": 0.83, "safety": 0.82},
        {"rank": 2, "treatment": "Beta-blocker + ACE inhibitor",         "efficacy": 0.80, "safety": 0.80},
    ],
    8: [
        {"rank": 1, "treatment": "IV Labetalol — emergency BP control", "efficacy": 0.92, "safety": 0.70},
        {"rank": 2, "treatment": "IV Sodium Nitroprusside",              "efficacy": 0.90, "safety": 0.68},
    ],
    9: [
        {"rank": 1, "treatment": "Salbutamol inhaler 2 puffs PRN",      "efficacy": 0.85, "safety": 0.90},
        {"rank": 2, "treatment": "Ipratropium + Salbutamol nebulizer",   "efficacy": 0.82, "safety": 0.88},
    ],
    10: [
        {"rank": 1, "treatment": "ICU admission + full monitoring",      "efficacy": 0.88, "safety": 0.65},
        {"rank": 2, "treatment": "Specialist multi-disciplinary care",   "efficacy": 0.85, "safety": 0.68},
    ],
}


def rule_based_action(patient_data):
    """
    Multi-disease medical rule-based decision layer.
    Covers: Fever, Infection, Diabetes, Hypertension,
            Respiratory, Critical conditions.
    """
    temp    = float(patient_data.get("temperature",             98.6))
    wbc     = float(patient_data.get("wbc",                     7000))
    glucose = float(patient_data.get("glucose",                  100))
    hba1c   = float(patient_data.get("hba1c",                   5.5))
    bp_sys  = float(patient_data.get("blood_pressure_systolic",  120))
    bp_dia  = float(patient_data.get("blood_pressure_diastolic", 80))
    spo2    = float(patient_data.get("spo2",                      98))
    creat   = float(patient_data.get("creatinine",              1.0))
    hr      = float(patient_data.get("heart_rate",               72))
    resp    = float(patient_data.get("respiratory_rate",          16))
    alt     = float(patient_data.get("liver_enzyme_alt",          25))

    # ── 1. CRITICAL / MULTI-ORGAN ────────────────────────────────
    critical_conditions = sum([
        spo2 < 88,
        glucose > 350,
        hba1c > 12.0,
        creat > 3.0,
        wbc > 18000,
        bp_sys > 200,
        temp > 105.0,
        hr > 130,
        resp > 30,
    ])
    if critical_conditions >= 2:
        return 10

    # ── 2. HYPERTENSIVE CRISIS ───────────────────────────────────
    if bp_sys > 180 or bp_dia > 120:
        return 8

    # ── 3. RESPIRATORY / ASTHMA ──────────────────────────────────
    if spo2 < 92 or resp > 24:
        return 9

    # ── 4. SEVERE DIABETES ───────────────────────────────────────
    if glucose > 300 or hba1c > 10.0:
        return 5

    # ── 5. MODERATE DIABETES ─────────────────────────────────────
    if glucose > 200 or hba1c > 8.0:
        return 4

    # ── 6. MODERATE HYPERTENSION ─────────────────────────────────
    if bp_sys > 150 or bp_dia > 100:
        return 7

    # ── 7. MODERATE INFECTION (Fever + High WBC) ─────────────────
    if temp > 101.0 and wbc > 12000:
        return 2

    # ── 8. MILD DIABETES ─────────────────────────────────────────
    if (glucose > 140 and hba1c > 6.5):
        return 3

    # ── 9. MILD HYPERTENSION ─────────────────────────────────────
    if bp_sys > 140 or bp_dia > 90:
        return 6

    # ── 10. MILD FEVER / INFECTION ───────────────────────────────
    if temp > 100.4 or wbc > 10500:
        return 1

    # ── 11. HEALTHY ──────────────────────────────────────────────
    return 0


def get_recommendation(patient_data):
    # ── Step 1: RL agent decision ────────────────────────────────
    state      = encode_patient(patient_data)
    rl_action  = agent.choose_action(state)
    confidence = agent.get_confidence(state)

    # ── Step 2: Rule-based decision ──────────────────────────────
    rule_action = rule_based_action(patient_data)

    # ── Step 3: Final = higher urgency wins ──────────────────────
    final_action = max(rl_action, rule_action)

    # ── Step 4: Confidence boost ─────────────────────────────────
    if rl_action == rule_action:
        confidence = min(1.0, confidence + 0.5)
    else:
        confidence = min(1.0, confidence + 0.25)

    return {
        "action":         int(final_action),
        "treatment_name": TREATMENT_NAMES.get(final_action, "Unknown"),
        "alternatives":   ALTERNATIVES.get(final_action, []),
        "confidence":     round(confidence, 2),
    }