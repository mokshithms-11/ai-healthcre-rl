import React from 'react';

const Badge = ({ children, type = 'blue' }) => {
  const styles = {
    blue:   'bg-blue-100 text-blue-800',
    green:  'bg-green-100 text-green-800',
    yellow: 'bg-yellow-100 text-yellow-800',
    red:    'bg-red-100 text-red-800',
    purple: 'bg-purple-100 text-purple-800',
  };
  return <span className={`text-xs font-semibold px-2.5 py-1 rounded-full ${styles[type]}`}>{children}</span>;
};

const Card = ({ icon, title, children }) => (
  <div className="bg-white rounded-xl border border-gray-100 shadow-sm p-4 mb-4">
    <h3 className="text-sm font-bold text-gray-700 mb-3 flex items-center gap-2">
      <span>{icon}</span>{title}
    </h3>
    {children}
  </div>
);

export default function ResultCard({ result }) {
  if (!result) return null;
  const { recommended_treatment, alternative_treatments,
          safety_alerts, explainability, predicted_outcomes, follow_up_plan } = result;

  const conf = parseFloat(recommended_treatment.confidence_score);
  const confType = conf >= 80 ? 'green' : conf >= 70 ? 'yellow' : 'red';

  return (
    <div>
      <h2 className="text-lg font-bold text-gray-800 mb-4">🤖 AI Recommendation Report</h2>

      {/* Primary */}
      <Card icon="💊" title="Primary Treatment Recommendation">
        <div className="flex flex-wrap justify-between items-start gap-3">
          <div>
            <p className="text-base font-bold text-blue-700">{recommended_treatment.name}</p>
            <p className="text-xs text-gray-400 mt-1">Action Level: {recommended_treatment.action_id}</p>
          </div>
          <div className="flex flex-col gap-1.5 items-end">
            <Badge type={confType}>Confidence: {recommended_treatment.confidence_score}</Badge>
            {recommended_treatment.needs_physician_review && (
              <Badge type="red">⚠️ Physician Review Required</Badge>
            )}
          </div>
        </div>
      </Card>

      {/* Safety */}
      {safety_alerts?.length > 0 && (
        <Card icon="🛡️" title="Safety Alerts">
          {safety_alerts.map((a, i) => (
            <div key={i} className="bg-red-50 border border-red-200 rounded-lg px-3 py-2 text-sm text-red-700 mb-2">{a}</div>
          ))}
        </Card>
      )}

      {/* Alternatives */}
      <Card icon="🔀" title="Alternative Treatments">
        {alternative_treatments.map((a, i) => (
          <div key={i} className="flex items-center justify-between bg-gray-50 rounded-lg px-3 py-2.5 mb-2">
            <p className="text-sm font-medium text-gray-700">#{a.rank} {a.treatment}</p>
            <div className="flex gap-2">
              <Badge type="blue">Efficacy {Math.round(a.efficacy * 100)}%</Badge>
              <Badge type="green">Safety {Math.round(a.safety * 100)}%</Badge>
            </div>
          </div>
        ))}
      </Card>

      {/* Explainability */}
      <Card icon="🔍" title="Explainability Report">
        <p className="text-sm text-gray-700 mb-3 leading-relaxed">{explainability.rationale}</p>
        <p className="text-xs font-semibold text-gray-400 uppercase mb-2">Key Factors</p>
        <div className="flex flex-wrap gap-2">
          {explainability.key_factors.map((f, i) => (
            <span key={i} className="bg-blue-50 text-blue-700 text-xs px-2.5 py-1 rounded-full">{f}</span>
          ))}
        </div>
      </Card>

      {/* Outcomes */}
      <Card icon="📈" title="Predicted Outcomes">
        <div className="grid grid-cols-2 gap-3">
          {Object.entries(predicted_outcomes).map(([k, v]) => (
            <div key={k} className="bg-gray-50 rounded-lg px-3 py-2.5">
              <p className="text-xs text-gray-400 capitalize mb-0.5">{k.replace(/_/g, ' ')}</p>
              <p className="text-sm font-bold text-gray-800">{v}</p>
            </div>
          ))}
        </div>
      </Card>

      {/* Follow-up */}
      <Card icon="📅" title="Follow-Up Plan">
        <div className="mb-3">
          <p className="text-xs text-gray-400">Next Checkup</p>
          <p className="text-sm font-bold text-gray-800 mt-0.5">In {follow_up_plan.next_checkup}</p>
        </div>
        <p className="text-xs text-gray-400 mb-2">Lab Tests to Monitor</p>
        <div className="flex flex-wrap gap-2 mb-3">
          {follow_up_plan.lab_tests?.map((t, i) => (
            <span key={i} className="bg-purple-50 text-purple-700 text-xs px-2.5 py-1 rounded-full">{t}</span>
          ))}
        </div>
        <p className="text-xs text-gray-400 mb-2">Lifestyle Recommendations</p>
        <ul className="space-y-1">
          {follow_up_plan.lifestyle?.map((l, i) => (
            <li key={i} className="text-sm text-gray-700 flex items-start gap-2">
              <span className="text-green-500 mt-0.5">✓</span>{l}
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}