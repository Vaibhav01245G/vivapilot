import { useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import axios from 'axios'

export default function StudentLogin({ setSessionData, onNext }) {
  // Reads ?test_code=TEST-XXXX from the URL if the teacher shared a link
  const [searchParams] = useSearchParams() 

  const [form, setForm] = useState({ 
    student_name: '', 
    enrollment_no: '', 
    semester: '', 
    section: '', 
    year: '', 
    test_code: searchParams.get('test_code') || '' 
  })
  
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleStart = async () => {
    // Basic validation
    if (!form.student_name || !form.enrollment_no || !form.test_code) {
      return setError("Please fill in Name, Enrollment, and Test Code")
    }
    
    setLoading(true)
    setError('')
    
    try {
      // 1. Verify the Test Code exists in the teacher's database
      await axios.get(`http://localhost:8000/api/admin/test/${form.test_code}`)
      
      // 2. Update the global state in App.jsx
      setSessionData({ ...form }) 
      
      // 3. Trigger the navigation (App.jsx handles the actual route change)
      onNext() 
      
    } catch (e) {
      setError("Invalid Test Code. Please check with your teacher.")
      setLoading(false)
    }
  }

  return (
    <div className="flex items-center justify-center min-h-screen">
      <div className="bg-surface border border-gray-800 p-8 rounded-xl w-full max-w-md shadow-2xl space-y-4">
        
        <div className="text-center mb-6">
          <h2 className="text-2xl font-bold">Student Login</h2>
          <p className="text-sm text-gray-400 mt-1">Enter your details to begin the viva</p>
        </div>

        {error && (
          <div className="bg-red-500/10 border border-red-500 text-red-500 p-3 rounded-lg text-sm">
            {error}
          </div>
        )}

        <div>
          <label className="text-xs text-gray-400 mb-1 block">Test Code (Provided by Teacher)</label>
          <input 
            value={form.test_code}
            onChange={e => setForm({...form, test_code: e.target.value.toUpperCase()})}
            placeholder="e.g. TEST-A1B2" 
            className="w-full p-3 bg-background border border-primary rounded-lg text-white font-mono tracking-widest uppercase focus:outline-none" 
          />
        </div>

        <div>
          <label className="text-xs text-gray-400 mb-1 block">Full Name</label>
          <input 
            value={form.student_name}
            onChange={e => setForm({...form, student_name: e.target.value})}
            placeholder="John Doe" 
            className="w-full p-3 bg-background border border-gray-700 rounded-lg focus:border-primary focus:outline-none text-white" 
          />
        </div>

        <div>
          <label className="text-xs text-gray-400 mb-1 block">Enrollment Number</label>
          <input 
            value={form.enrollment_no}
            onChange={e => setForm({...form, enrollment_no: e.target.value})}
            placeholder="0103AL241440" 
            className="w-full p-3 bg-background border border-gray-700 rounded-lg focus:border-primary focus:outline-none text-white" 
          />
        </div>

        <div className="flex gap-3">
          <div className="flex-1">
            <label className="text-xs text-gray-400 mb-1 block">Semester</label>
            <input 
              value={form.semester}
              onChange={e => setForm({...form, semester: e.target.value})}
              placeholder="V" 
              className="w-full p-3 bg-background border border-gray-700 rounded-lg focus:border-primary focus:outline-none text-white" 
            />
          </div>
          <div className="flex-1">
            <label className="text-xs text-gray-400 mb-1 block">Section</label>
            <input 
              value={form.section}
              onChange={e => setForm({...form, section: e.target.value})}
              placeholder="A" 
              className="w-full p-3 bg-background border border-gray-700 rounded-lg focus:border-primary focus:outline-none text-white" 
            />
          </div>
          <div className="flex-1">
            <label className="text-xs text-gray-400 mb-1 block">Year</label>
            <input 
              value={form.year}
              onChange={e => setForm({...form, year: e.target.value})}
              placeholder="2025" 
              className="w-full p-3 bg-background border border-gray-700 rounded-lg focus:border-primary focus:outline-none text-white" 
            />
          </div>
        </div>

        <button 
          onClick={handleStart} 
          disabled={loading}
          className="w-full bg-primary hover:bg-indigo-500 disabled:opacity-50 py-3 rounded-lg font-bold mt-4 transition-all text-white"
        >
          {loading ? 'Verifying...' : 'Enter Exam'}
        </button>
      </div>
    </div>
  )
}