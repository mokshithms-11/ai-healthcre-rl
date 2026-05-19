import React from 'react';

const Stat = ({ label, value, color }) => {
  const colors = {
    blue:   'border-blue-400 bg-blue-50 text-blue-700',
    green:  'border-green-400 bg-green-50 text-green-700',
    yellow: 'border-yellow-400 bg-yellow-50 text-yellow-700',
    red:    'border-red-400 bg-red-50 text-red-700',
  };
  return (
    <div className={`border-l-4 rounded-lg p-4 ${colors[color]}`}>
      <p className="text-xs font-semibold opacity-60 uppercase">{label}</p>
      <p className="text-2xl font-bold mt-1">{value}</p>
    </div>
  );
};

export default function Dashboard({ history }) {
  if (!history?.length)
    return (
      <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-10 text-center">
        <p className="text-gray-400 text-sm">No session data yet. Submit a patient form to begin.</p>
      </div>
    );

  const total   = history.length;
  const review  = history.filter(h => h.recommended_treatment?.needs_physician_review).length;
  const alerts  = history.filter(h => h.safety_alerts?.length > 0).length;
  const avgConf = Math.round(
    history.reduce((s, h) => s + parseFloat(h.recommended_treatment?.confidence_score || 0), 0) / total
  );

  return (
    <div className="bg-white rounded-2xl shadow-md p-6">
      <h2 className="text-lg font-bold text-gray-800 mb-5">📊 Session Dashboard</h2>

      <div className="grid grid-cols-2 gap-3 mb-6">
        <Stat label="Total Patients"    value={total}         color="blue"   />
        <Stat label="Avg Confidence"    value={`${avgConf}%`} color="green"  />
        <Stat label="Review Required"   value={review}        color="yellow" />
        <Stat label="With Safety Alerts" value={alerts}       color="red"    />
      </div>

      <h3 className="text-sm font-bold text-gray-600 mb-3">Recent Recommendations</h3>
      <div className="space-y-2 max-h-72 overflow-y-auto pr-1">
        {[...history].reverse().map((h, i) => (
          <div key={i} className="flex items-center justify-between bg-gray-50 rounded-lg px-4 py-2.5 text-sm">
            <div>
              <span className="font-semibold text-gray-700">
                #{history.length - i} —
              </span>
              <span className="text-gray-600 ml-1">{h.recommended_treatment?.name}</span>
            </div>
            <div className="flex items-center gap-2">
              <span className="text-xs text-gray-400">{h.recommended_treatment?.confidence_score}</span>
              {h.recommended_treatment?.needs_physician_review && (
                <span className="text-xs bg-red-100 text-red-600 px-2 py-0.5 rounded-full">Review</span>
              )}
              {h.safety_alerts?.length > 0 && (
                <span className="text-xs bg-yellow-100 text-yellow-700 px-2 py-0.5 rounded-full">Alert</span>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}