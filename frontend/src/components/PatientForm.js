import React, { useState, useCallback } from 'react';

const defaultForm = {
  age: '', gender: 'male', weight: '', height: '', bmi: '',
  smoking: 'never', alcohol: 'none', activity_level: 'moderate',
  num_past_diagnoses: '', num_past_treatments: '',
  has_allergies: false, has_drug_reactions: false, num_family_conditions: '',
  heart_rate: '', blood_pressure_systolic: '', blood_pressure_diastolic: '',
  spo2: '', temperature: '', respiratory_rate: '',
  glucose: '', hba1c: '', creatinine: '', liver_enzyme_alt: '',
  hemoglobin: '', wbc: '',
  num_active_medications: '', num_otc_drugs: '', avg_medication_duration_days: '',
};

const inp = "w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white text-gray-800";
const lbl = "block text-xs font-semibold text-gray-500 mb-1 uppercase tracking-wide";

export default function PatientForm({ onSubmit, loading }) {
  const [form, setForm]   = useState(defaultForm);
  const [step, setStep]   = useState(0);

  const steps = ['Demographics', 'Medical History', 'Vitals', 'Lab Results', 'Medications'];

  const handle = useCallback((e) => {
    const { name, value, type, checked } = e.target;
    setForm(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  }, []);

  return (
    <div className="bg-white rounded-2xl shadow-md p-6">
      <h2 className="text-lg font-bold text-gray-800 mb-1">Patient Input Form</h2>
      <p className="text-xs text-gray-400 mb-5">Complete all sections for accurate AI recommendation</p>

      {/* Step Tabs */}
      <div className="flex gap-1 mb-6 flex-wrap">
        {steps.map((s, i) => (
          <button key={i} type="button" onClick={() => setStep(i)}
            className={`px-3 py-1.5 rounded-full text-xs font-semibold transition-all ${
              step === i ? 'bg-blue-600 text-white shadow-sm'
              : i < step  ? 'bg-green-100 text-green-700'
                          : 'bg-gray-100 text-gray-500 hover:bg-gray-200'
            }`}>
            {i < step ? '✓ ' : `${i + 1}. `}{s}
          </button>
        ))}
      </div>

      <form onSubmit={(e) => { e.preventDefault(); onSubmit(form); }}>
        <div className="min-h-[260px]">

          {/* ── STEP 0: Demographics ── */}
          {step === 0 && (
            <div className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label htmlFor="age" className={lbl}>Age (years)</label>
                  <input id="age" name="age" type="text" inputMode="decimal"
                    value={form.age} onChange={handle}
                    className={inp} placeholder="e.g. 28" autoComplete="off" />
                </div>
                <div>
                  <label htmlFor="weight" className={lbl}>Weight (kg)</label>
                  <input id="weight" name="weight" type="text" inputMode="decimal"
                    value={form.weight} onChange={handle}
                    className={inp} placeholder="e.g. 70" autoComplete="off" />
                </div>
                <div>
                  <label htmlFor="height" className={lbl}>Height (cm)</label>
                  <input id="height" name="height" type="text" inputMode="decimal"
                    value={form.height} onChange={handle}
                    className={inp} placeholder="e.g. 170" autoComplete="off" />
                </div>
                <div>
                  <label htmlFor="bmi" className={lbl}>BMI</label>
                  <input id="bmi" name="bmi" type="text" inputMode="decimal"
                    value={form.bmi} onChange={handle}
                    className={inp} placeholder="e.g. 24.2" autoComplete="off" />
                </div>
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label htmlFor="gender" className={lbl}>Gender</label>
                  <select id="gender" name="gender" value={form.gender} onChange={handle} className={inp}>
                    <option value="male">Male</option>
                    <option value="female">Female</option>
                    <option value="other">Other</option>
                  </select>
                </div>
                <div>
                  <label htmlFor="smoking" className={lbl}>Smoking Status</label>
                  <select id="smoking" name="smoking" value={form.smoking} onChange={handle} className={inp}>
                    <option value="never">Never</option>
                    <option value="former">Former</option>
                    <option value="current">Current</option>
                  </select>
                </div>
                <div>
                  <label htmlFor="alcohol" className={lbl}>Alcohol Use</label>
                  <select id="alcohol" name="alcohol" value={form.alcohol} onChange={handle} className={inp}>
                    <option value="none">None</option>
                    <option value="light">Light</option>
                    <option value="moderate">Moderate</option>
                    <option value="heavy">Heavy</option>
                  </select>
                </div>
                <div>
                  <label htmlFor="activity_level" className={lbl}>Activity Level</label>
                  <select id="activity_level" name="activity_level" value={form.activity_level} onChange={handle} className={inp}>
                    <option value="sedentary">Sedentary</option>
                    <option value="light">Light</option>
                    <option value="moderate">Moderate</option>
                    <option value="active">Active</option>
                  </select>
                </div>
              </div>
            </div>
          )}

          {/* ── STEP 1: Medical History ── */}
          {step === 1 && (
            <div className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label htmlFor="num_past_diagnoses" className={lbl}>Past Diagnoses (count)</label>
                  <input id="num_past_diagnoses" name="num_past_diagnoses" type="text" inputMode="decimal"
                    value={form.num_past_diagnoses} onChange={handle}
                    className={inp} placeholder="e.g. 2" autoComplete="off" />
                </div>
                <div>
                  <label htmlFor="num_past_treatments" className={lbl}>Past Treatments (count)</label>
                  <input id="num_past_treatments" name="num_past_treatments" type="text" inputMode="decimal"
                    value={form.num_past_treatments} onChange={handle}
                    className={inp} placeholder="e.g. 1" autoComplete="off" />
                </div>
                <div>
                  <label htmlFor="num_family_conditions" className={lbl}>Family Conditions (count)</label>
                  <input id="num_family_conditions" name="num_family_conditions" type="text" inputMode="decimal"
                    value={form.num_family_conditions} onChange={handle}
                    className={inp} placeholder="e.g. 1" autoComplete="off" />
                </div>
              </div>
              <div className="space-y-3 mt-2">
                <label htmlFor="has_allergies"
                  className="flex items-center gap-3 cursor-pointer p-3 border border-gray-200 rounded-lg hover:bg-gray-50 transition">
                  <input id="has_allergies" type="checkbox" name="has_allergies"
                    checked={form.has_allergies} onChange={handle}
                    className="w-4 h-4 accent-blue-600" />
                  <span className="text-sm text-gray-700">Known Drug / Food Allergies</span>
                </label>
                <label htmlFor="has_drug_reactions"
                  className="flex items-center gap-3 cursor-pointer p-3 border border-gray-200 rounded-lg hover:bg-gray-50 transition">
                  <input id="has_drug_reactions" type="checkbox" name="has_drug_reactions"
                    checked={form.has_drug_reactions} onChange={handle}
                    className="w-4 h-4 accent-blue-600" />
                  <span className="text-sm text-gray-700">Prior Adverse Drug Reactions</span>
                </label>
              </div>
            </div>
          )}

          {/* ── STEP 2: Vitals ── */}
          {step === 2 && (
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label htmlFor="heart_rate" className={lbl}>Heart Rate (bpm)</label>
                <input id="heart_rate" name="heart_rate" type="text" inputMode="decimal"
                  value={form.heart_rate} onChange={handle}
                  className={inp} placeholder="e.g. 72" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="blood_pressure_systolic" className={lbl}>BP Systolic (mmHg)</label>
                <input id="blood_pressure_systolic" name="blood_pressure_systolic" type="text" inputMode="decimal"
                  value={form.blood_pressure_systolic} onChange={handle}
                  className={inp} placeholder="e.g. 120" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="blood_pressure_diastolic" className={lbl}>BP Diastolic (mmHg)</label>
                <input id="blood_pressure_diastolic" name="blood_pressure_diastolic" type="text" inputMode="decimal"
                  value={form.blood_pressure_diastolic} onChange={handle}
                  className={inp} placeholder="e.g. 80" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="spo2" className={lbl}>SpO₂ (%)</label>
                <input id="spo2" name="spo2" type="text" inputMode="decimal"
                  value={form.spo2} onChange={handle}
                  className={inp} placeholder="e.g. 98" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="temperature" className={lbl}>Temperature (°F)</label>
                <input id="temperature" name="temperature" type="text" inputMode="decimal"
                  value={form.temperature} onChange={handle}
                  className={inp} placeholder="e.g. 102.5" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="respiratory_rate" className={lbl}>Respiratory Rate (/min)</label>
                <input id="respiratory_rate" name="respiratory_rate" type="text" inputMode="decimal"
                  value={form.respiratory_rate} onChange={handle}
                  className={inp} placeholder="e.g. 16" autoComplete="off" />
              </div>
            </div>
          )}

          {/* ── STEP 3: Lab Results ── */}
          {step === 3 && (
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label htmlFor="glucose" className={lbl}>Glucose (mg/dL)</label>
                <input id="glucose" name="glucose" type="text" inputMode="decimal"
                  value={form.glucose} onChange={handle}
                  className={inp} placeholder="e.g. 95" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="hba1c" className={lbl}>HbA1c (%)</label>
                <input id="hba1c" name="hba1c" type="text" inputMode="decimal"
                  value={form.hba1c} onChange={handle}
                  className={inp} placeholder="e.g. 5.2" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="creatinine" className={lbl}>Creatinine (mg/dL)</label>
                <input id="creatinine" name="creatinine" type="text" inputMode="decimal"
                  value={form.creatinine} onChange={handle}
                  className={inp} placeholder="e.g. 1.0" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="liver_enzyme_alt" className={lbl}>Liver ALT (U/L)</label>
                <input id="liver_enzyme_alt" name="liver_enzyme_alt" type="text" inputMode="decimal"
                  value={form.liver_enzyme_alt} onChange={handle}
                  className={inp} placeholder="e.g. 25" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="hemoglobin" className={lbl}>Hemoglobin (g/dL)</label>
                <input id="hemoglobin" name="hemoglobin" type="text" inputMode="decimal"
                  value={form.hemoglobin} onChange={handle}
                  className={inp} placeholder="e.g. 14" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="wbc" className={lbl}>WBC (cells/µL)</label>
                <input id="wbc" name="wbc" type="text" inputMode="decimal"
                  value={form.wbc} onChange={handle}
                  className={inp} placeholder="e.g. 7000" autoComplete="off" />
              </div>
            </div>
          )}

          {/* ── STEP 4: Medications ── */}
          {step === 4 && (
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label htmlFor="num_active_medications" className={lbl}>Active Prescriptions</label>
                <input id="num_active_medications" name="num_active_medications" type="text" inputMode="decimal"
                  value={form.num_active_medications} onChange={handle}
                  className={inp} placeholder="e.g. 2" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="num_otc_drugs" className={lbl}>OTC / Supplements</label>
                <input id="num_otc_drugs" name="num_otc_drugs" type="text" inputMode="decimal"
                  value={form.num_otc_drugs} onChange={handle}
                  className={inp} placeholder="e.g. 1" autoComplete="off" />
              </div>
              <div>
                <label htmlFor="avg_medication_duration_days" className={lbl}>Avg Duration (days)</label>
                <input id="avg_medication_duration_days" name="avg_medication_duration_days" type="text" inputMode="decimal"
                  value={form.avg_medication_duration_days} onChange={handle}
                  className={inp} placeholder="e.g. 30" autoComplete="off" />
              </div>
            </div>
          )}

        </div>

        {/* Navigation */}
        <div className="flex justify-between mt-6 pt-4 border-t border-gray-100">
          <button type="button"
            onClick={() => setStep(s => Math.max(0, s - 1))}
            disabled={step === 0}
            className="px-4 py-2 rounded-lg bg-gray-100 text-gray-600 text-sm font-medium disabled:opacity-30 hover:bg-gray-200 transition">
            ← Back
          </button>

          {step < steps.length - 1 ? (
            <button type="button"
              onClick={() => setStep(s => s + 1)}
              className="px-5 py-2 rounded-lg bg-blue-600 text-white text-sm font-semibold hover:bg-blue-700 transition">
              Next →
            </button>
          ) : (
            <button type="submit" disabled={loading}
              className="px-6 py-2 rounded-lg bg-green-600 text-white text-sm font-bold hover:bg-green-700 disabled:opacity-50 transition">
              {loading ? '⏳ Analyzing...' : '🤖 Get AI Recommendation'}
            </button>
          )}
        </div>
      </form>
    </div>
  );
}