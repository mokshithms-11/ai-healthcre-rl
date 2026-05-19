def apply_safety(action, patient_data=None):
    if patient_data is None:
        return int(action), []

    alerts = []
    creatinine       = float(patient_data.get("creatinine", 1.0))
    has_reactions    = bool(patient_data.get("has_drug_reactions", False))
    has_allergies    = bool(patient_data.get("has_allergies", False))
    num_meds         = int(patient_data.get("num_active_medications", 0))
    spo2             = float(patient_data.get("spo2", 98))
    bp_sys           = float(patient_data.get("blood_pressure_systolic", 120))

    if creatinine > 2.0 and action == 3:
        action = 2
        alerts.append("⚠️ Intensive treatment reduced — high creatinine indicates kidney risk")

    if (has_reactions or has_allergies) and action in [2, 3]:
        action = 1
        alerts.append("⚠️ Treatment stepped down — prior drug reactions or allergies detected")

    if num_meds > 7 and action == 3:
        action = 2
        alerts.append("⚠️ Dosage adjusted — patient on multiple medications (polypharmacy risk)")

    if spo2 < 90:
        alerts.append("🚨 Critical: SpO2 below 90% — immediate respiratory evaluation required")

    if bp_sys > 180:
        alerts.append("🚨 Critical: Hypertensive crisis range — urgent medical attention required")

    return int(action), alerts