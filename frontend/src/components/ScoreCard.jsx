export default function ScoreCard({ scorecard, sessionId }) {
  if (!scorecard) return null
  const risk = scorecard.plagiarism_risk
  const riskColor = { low: 'text-green-600', medium: 'text-yellow-600', high: 'text-red-600' }

  return (
    <div className="bg-white border rounded-xl p-6 shadow-sm">
      <h2 className="text-xl font-bold mb-4">Viva Diagnostic Report</h2>
      <div className="grid grid-cols-3 gap-4 mb-4">
        {[
          ['Logic', scorecard.logic_score],
          ['Depth', scorecard.depth_score],
          ['Articulation', scorecard.articulation_score]
        ].map(([label, val]) => (
          <div key={label} className="text-center p-3 bg-gray-50 rounded-lg">
            <div className="text-3xl font-bold text-blue-700">{val}</div>
            <div className="text-xs text-gray-600 mt-1">{label} / 10</div>
          </div>
        ))}
      </div>
      <div className="mb-4">
        <span className="font-semibold">AI-Plagiarism Risk: </span>
        <span className={`font-bold ${riskColor[risk]}`}>{risk.toUpperCase()}</span>
      </div>
      <a href={`/api/report/${sessionId}`} target="_blank" rel="noreferrer"
        className="inline-block bg-blue-600 text-white px-5 py-2 rounded-lg hover:bg-blue-700">
        Download PDF Report
      </a>
    </div>
  )
}