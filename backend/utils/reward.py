def calculate_reward(state, action):
    (age, gender, weight, height, bmi,
     smoking, alcohol, activity,
     num_diagnoses, num_treatments,
     has_allergies, has_drug_reactions, family_conditions,
     heart_rate, bp_sys, bp_dia, spo2, temp, resp_rate,
     glucose, hba1c, creatinine, alt, hemoglobin, wbc,
     num_meds, num_otc, med_duration) = state

    reward = 0

    # ── FEVER / INFECTION ────────────────────────────────────────
    if temp > 104.0:
        if action == 10:  reward += 20
        elif action == 2: reward += 10
        elif action == 0: reward -= 20
    elif temp > 101.0 and wbc > 12000:
        if action == 2:   reward += 20
        elif action == 1: reward += 10
        elif action == 0: reward -= 15
    elif temp > 100.4:
        if action == 1:   reward += 20
        elif action == 0: reward -= 10
        elif action == 2: reward += 5
    elif temp > 99.0:
        if action == 1:   reward += 8
        elif action == 0: reward += 3
    else:
        if action == 0:   reward += 3

    # ── WBC INFECTION ────────────────────────────────────────────
    if wbc > 16000:
        if action == 10:  reward += 15
        elif action == 2: reward += 10
        elif action == 0: reward -= 12
    elif wbc > 12000:
        if action in [1, 2]: reward += 10
        elif action == 0:    reward -= 8
    elif wbc > 10500:
        if action == 1:      reward += 8
        elif action == 0:    reward -= 3

    # ── DIABETES ─────────────────────────────────────────────────
    if glucose > 300 or hba1c > 10.0:
        if action == 5:   reward += 20
        elif action == 4: reward += 10
        elif action == 0: reward -= 20
    elif glucose > 200 or hba1c > 8.0:
        if action == 4:   reward += 20
        elif action == 3: reward += 10
        elif action == 0: reward -= 15
    elif glucose > 140 and hba1c > 6.5:
        if action == 3:   reward += 20
        elif action == 4: reward += 8
        elif action == 0: reward -= 10
    else:
        if action in [3, 4, 5]: reward -= 5

    # ── HYPERTENSION ─────────────────────────────────────────────
    if bp_sys > 180 or bp_dia > 120:
        if action == 8:   reward += 20
        elif action == 7: reward += 8
        elif action == 0: reward -= 20
    elif bp_sys > 150 or bp_dia > 100:
        if action == 7:   reward += 20
        elif action == 6: reward += 10
        elif action == 0: reward -= 12
    elif bp_sys > 140 or bp_dia > 90:
        if action == 6:   reward += 20
        elif action == 7: reward += 8
        elif action == 0: reward -= 8
    else:
        if action in [6, 7, 8]: reward -= 5

    # ── RESPIRATORY ──────────────────────────────────────────────
    if spo2 < 88:
        if action == 10:  reward += 20
        elif action == 9: reward += 12
        elif action == 0: reward -= 20
    elif spo2 < 92:
        if action == 9:   reward += 20
        elif action == 10: reward += 8
        elif action == 0: reward -= 15

    if resp_rate > 28:
        if action in [9, 10]: reward += 10
        elif action == 0:     reward -= 10
    elif resp_rate > 22:
        if action == 9:       reward += 8

    # ── CRITICAL MULTI-ORGAN ─────────────────────────────────────
    critical = sum([
        spo2 < 88,
        glucose > 350,
        creatinine > 3.0,
        wbc > 18000,
        bp_sys > 200,
        temp > 105.0,
    ])
    if critical >= 2:
        if action == 10:  reward += 25
        elif action == 0: reward -= 25

    # ── KIDNEY SAFETY ────────────────────────────────────────────
    if creatinine > 2.0:
        if action in [4, 5]: reward -= 10
    if creatinine > 1.5:
        if action == 5:      reward -= 5

    # ── ALLERGY / DRUG REACTION SAFETY ──────────────────────────
    if has_allergies or has_drug_reactions:
        if action in [2, 4, 5, 7, 8]: reward -= 10

    # ── POLYPHARMACY ─────────────────────────────────────────────
    if num_meds > 7:
        if action in [5, 8, 10]: reward -= 8

    return reward