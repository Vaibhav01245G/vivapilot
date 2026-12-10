export default function VivaTimeline({ entries }) {
  return (
    <div className="space-y-3 max-h-[500px] overflow-y-auto p-3 bg-gray-50 rounded-lg">
      {entries.length === 0 && (
        <p className="text-sm text-gray-500 text-center py-6">
          Viva transcript will appear here…
        </p>
      )}
      {entries.map((e, i) => (
        <div key={i} className={`p-3 rounded-lg text-sm
          ${e.role === 'examiner'
            ? 'bg-blue-100 border-l-4 border-blue-600'
            : 'bg-green-100 border-l-4 border-green-600 ml-6'}`}>
          <div className="font-semibold mb-1 text-xs uppercase">
            {e.role === 'examiner' ? 'Examiner' : 'Student'}
          </div>
          <div>{e.text}</div>
        </div>
      ))}
    </div>
  )
}