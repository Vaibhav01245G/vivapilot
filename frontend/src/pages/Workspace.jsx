import { useState, useEffect } from 'react'
import Editor from '@monaco-editor/react'
import { ArrowRight, Loader2 } from 'lucide-react'
import { submitCode, startViva } from '../api'
import axios from 'axios'

const LANGUAGES = [
  { id: 'python', label: 'Python', defaultCode: `def solve(nums):\n    # Write your solution here\n    pass\n` },
  { id: 'java', label: 'Java', defaultCode: `class Solution {\n    public int solve(int[] nums) {\n        return 0;\n    }\n}\n` },
  { id: 'cpp', label: 'C++', defaultCode: `#include <vector>\nusing namespace std;\n\nint solve(vector<int>& nums) {\n    return 0;\n}\n` },
  { id: 'c', label: 'C', defaultCode: `#include <stdio.h>\n\nint solve(int* nums, int size) {\n    return 0;\n}\n` }
]

export default function Workspace({ sessionData, setSessionData, onNext }) {
  const [language, setLanguage] = useState('python')
  const [code, setCode] = useState(LANGUAGES[0].defaultCode)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [testDetails, setTestDetails] = useState(null)

    useEffect(() => {
    if (sessionData) {
      // Fetch the teacher's problem statement and constraints
      axios.get(`http://localhost:8000/api/admin/test/${sessionData.test_code}`)
        .then(res => setTestDetails(res.data))
        .catch(err => console.error("Could not load test details"))
    }
  }, [sessionData])

  // If someone manually goes to /workspace without logging in, show a message
  if (!sessionData) {
    return (
      <div className="flex flex-col items-center justify-center h-screen">
        <h2 className="text-xl mb-4">No active session found.</h2>
        <a href="/student-login" className="text-primary underline">Go to Student Login</a>
      </div>
    )
  }

  const handleLanguageChange = (e) => {
    const newLang = e.target.value
    setLanguage(newLang)
    setCode(LANGUAGES.find(l => l.id === newLang).defaultCode)
  }

  const handleSubmit = async () => {
    setLoading(true)
    setError('')
    try {
      // Submit code and student details
      const { data: sub } = await submitCode({ 
        ...sessionData, 
        code, 
        language 
      })
      
      // Start the viva session
      const { data: viva } = await startViva(sub.submission_id)
      
      // Save questions and session ID to state
      setSessionData({
        ...sessionData,
        code,
        language,
        metrics: viva.metrics,
        questions: viva.questions,
        sessionId: viva.session_id
      })
      onNext()
    } catch (e) {
      setError(e.response?.data?.detail || e.message)
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col h-screen p-6">
      <header className="flex justify-between items-center mb-6">
        <div>
          <h1 className="text-2xl font-bold">{testDetails?.title || 'Coding Workspace'}</h1>
          <p className="text-sm text-gray-400">
            Candidate: {sessionData?.student_name} ({sessionData?.enrollment_no}) | Code: {sessionData?.test_code}
          </p>
        </div>
        <button 
          onClick={handleSubmit}
          disabled={loading}
          className="flex items-center gap-2 bg-primary hover:bg-indigo-500 px-6 py-2 rounded-lg font-medium transition-all"
        >
          {loading ? <Loader2 className="animate-spin" size={18} /> : 'Submit & Begin Viva'}
          {!loading && <ArrowRight size={18} />}
        </button>
      </header>

      {error && <div className="bg-red-500/10 border border-red-500 text-red-500 p-3 rounded-lg mb-4">{error}</div>}

      <div className="grid grid-cols-3 gap-6 flex-1 overflow-hidden">
        {/* Left Side: Problem Details */}
        <div className="col-span-1 bg-surface border border-gray-800 rounded-xl p-6 flex flex-col gap-6 overflow-y-auto">
          <div>
            <label className="text-sm text-gray-400 mb-2 block">Language</label>
            <select value={language} onChange={handleLanguageChange} className="w-full bg-background border border-gray-700 rounded-lg p-3 text-white focus:outline-none focus:border-primary">
              {LANGUAGES.map(lang => <option key={lang.id} value={lang.id}>{lang.label}</option>)}
            </select>
          </div>
          
          <div>
            <label className="text-sm text-gray-400 mb-2 block">Problem Statement</label>
            <div className="bg-background border border-gray-700 rounded-lg p-4 text-sm leading-relaxed text-gray-300">
              <p className="font-semibold text-white mb-2">
                {testDetails?.problem_statement || "Loading problem..."}
              </p>
              {testDetails?.constraints && (
                <>
                  <p className="font-semibold text-white mt-4 mb-2">Constraints:</p>
                  <p className="whitespace-pre-wrap text-gray-400">{testDetails.constraints}</p>
                </>
              )}
            </div>
          </div>
        </div>

        {/* Right Side: Code Editor */}
        <div className="col-span-2 border border-gray-800 rounded-xl overflow-hidden">
          <Editor
            height="100%"
            language={language === 'cpp' ? 'cpp' : language}
            theme="vs-dark"
            value={code}
            onChange={(v) => setCode(v || '')}
            options={{ fontSize: 16, minimap: { enabled: false }, padding: { top: 20 } }}
          />
        </div>
      </div>
    </div>
  )
}