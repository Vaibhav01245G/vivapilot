import { useState } from 'react'
import { CheckCircle, Copy, Sparkles } from 'lucide-react'
import axios from 'axios'

export default function AdminPage() {
  const [form, setForm] = useState({ 
    title: '', 
    problem_statement: '', 
    constraints: '', 
    custom_questions: [] 
  })
  const [newQ, setNewQ] = useState('')
  const [testData, setTestData] = useState(null)
  const [loading, setLoading] = useState(false)

  // 1. Function to fill dummy data for the teacher demo
  const fillDummyData = () => {
    setForm({
      title: 'Array Rotation Algorithm',
      problem_statement: 'Write a function `rotate(nums, k)` that rotates an array to the right by k steps, where k is non-negative.',
      constraints: '1. Try to do it in-place with O(1) extra space.\n2. 1 <= nums.length <= 10^5',
      custom_questions: [
        'Can you explain the time and space complexity of your solution?',
        'What happens if k is greater than the length of the array?'
      ]
    })
  }

  // 2. Function to create the test
  const handleCreate = async () => {
    if (!form.title || !form.problem_statement) return alert("Please fill title and problem statement")
    setLoading(true)
    try {
      const { data } = await axios.post('http://localhost:8000/api/admin/create-test', form)
      setTestData(data)
    } catch (e) {
      alert("Error creating test: " + e.message)
    } finally {
      setLoading(false)
    }
  }

  // 3. Function to copy link to clipboard
  const copyLink = () => {
    const link = `${window.location.origin}/student-login?test_code=${testData.test_code}`
    navigator.clipboard.writeText(link)
    alert("Link copied to clipboard!")
  }

  return (
    <div className="max-w-4xl mx-auto p-10">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Teacher Admin Portal</h1>
        {!testData && (
          <button onClick={fillDummyData} className="flex items-center gap-2 text-primary bg-primary/10 px-4 py-2 rounded-lg hover:bg-primary/20 transition-all">
            <Sparkles size={18} /> Auto-Fill Demo Test
          </button>
        )}
      </div>
      
      {testData ? (
        <div className="bg-surface border border-green-500/50 p-8 rounded-xl text-center shadow-[0_0_30px_rgba(34,197,94,0.1)]">
          <CheckCircle className="mx-auto text-green-500 mb-4" size={48} />
          <h2 className="text-2xl font-bold mb-2">Test Created Successfully!</h2>
          <p className="text-gray-400 mb-6">Share this Test Code or Link with your students.</p>
          
          <div className="bg-background border border-gray-700 rounded-lg p-6 mb-6 inline-block w-full max-w-md">
            <p className="text-sm text-gray-500 mb-2 uppercase tracking-wider font-bold">Test Code</p>
            <div className="text-4xl font-mono font-bold text-primary tracking-widest mb-4">{testData.test_code}</div>
            
            <p className="text-sm text-gray-500 mb-2 uppercase tracking-wider font-bold">Direct Student Link</p>
            <div className="flex items-center gap-2">
              <input 
                readOnly 
                value={`${window.location.origin}/student-login?test_code=${testData.test_code}`}
                className="flex-1 bg-surface border border-gray-700 text-sm p-2 rounded text-gray-300"
              />
              <button onClick={copyLink} className="bg-primary hover:bg-indigo-500 p-2 rounded text-white">
                <Copy size={18} />
              </button>
            </div>
          </div>

          <div>
            <button onClick={() => window.location.reload()} className="text-gray-400 hover:text-white underline text-sm">
              Create another test
            </button>
          </div>
        </div>
      ) : (
        <div className="space-y-5 bg-surface p-8 rounded-xl border border-gray-800">
          <div>
            <label className="text-sm text-gray-400 mb-1 block">Test Title</label>
            <input value={form.title} placeholder="e.g. Mid-Term Coding Exam" className="w-full p-3 bg-background border border-gray-700 rounded-lg focus:border-primary outline-none" onChange={e => setForm({...form, title: e.target.value})} />
          </div>
          
          <div>
            <label className="text-sm text-gray-400 mb-1 block">Problem Statement</label>
            <textarea value={form.problem_statement} placeholder="Write the coding question here..." className="w-full p-3 bg-background border border-gray-700 rounded-lg h-24 focus:border-primary outline-none" onChange={e => setForm({...form, problem_statement: e.target.value})} />
          </div>
          
          <div>
            <label className="text-sm text-gray-400 mb-1 block">Constraints (Optional)</label>
            <textarea value={form.constraints} placeholder="e.g. Time complexity must be O(N)" className="w-full p-3 bg-background border border-gray-700 rounded-lg h-20 focus:border-primary outline-none" onChange={e => setForm({...form, constraints: e.target.value})} />
          </div>
          
          <div>
            <label className="text-sm text-gray-400 mb-2 block">Custom Viva Questions</label>
            <div className="flex gap-2 mb-3">
              <input 
                value={newQ} 
                onChange={e => setNewQ(e.target.value)} 
                placeholder="Ask a specific question about this code..." 
                className="flex-1 p-3 bg-background border border-gray-700 rounded-lg focus:border-primary outline-none" 
              />
              <button 
                onClick={() => { 
                  if(newQ.trim()) {
                    setForm({...form, custom_questions: [...form.custom_questions, newQ]}); 
                    setNewQ(''); 
                  } 
                }} 
                className="bg-gray-700 hover:bg-gray-600 px-6 rounded-lg font-medium"
              >
                Add
              </button>
            </div>
            {/* List of added questions */}
            <div className="space-y-2">
              {form.custom_questions.map((q, i) => (
                <div key={i} className="flex justify-between items-center text-sm bg-background p-3 rounded-lg border border-gray-800">
                  <span>{q}</span>
                  <button onClick={() => {
                    const updated = form.custom_questions.filter((_, idx) => idx !== i);
                    setForm({...form, custom_questions: updated});
                  }} className="text-red-400 hover:text-red-300 text-xs">Remove</button>
                </div>
              ))}
            </div>
          </div>

          <button 
            onClick={handleCreate} 
            disabled={loading}
            className="w-full bg-primary hover:bg-indigo-500 disabled:opacity-50 py-4 rounded-lg font-bold text-lg mt-4 transition-all"
          >
            {loading ? 'Generating...' : 'Generate Test Code & Link'}
          </button>
        </div>
      )}
    </div>
  )
}