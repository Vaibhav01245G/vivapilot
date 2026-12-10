import { useState, useRef, useEffect } from 'react'
import Editor from '@monaco-editor/react'
import { Mic, Square, Download, Loader2 } from 'lucide-react'
import { submitAnswer, finishViva, getTTS, transcribeAudio } from '../api'

export default function VivaRoom({ sessionData, onHome }) {
  if (!sessionData) return <div className="p-10 text-center">No active session. <button onClick={onHome} className="text-primary underline">Go back</button></div>

  const [currentQIndex, setCurrentQIndex] = useState(0)
  const [timeline, setTimeline] = useState([{ role: 'examiner', text: sessionData.questions[0].text }])
  const [recording, setRecording] = useState(false)
  const [loading, setLoading] = useState(false)
  const [scorecard, setScorecard] = useState(null)
  
  const mediaRef = useRef(null)
  const chunksRef = useRef([])

  // Auto-play first question
  //useEffect(() => {
   // playAudio(sessionData.questions[0].text)
  //}, [])

  const playAudio = async (text) => {
    try {
      const b64 = await getTTS(text)
      new Audio('data:audio/mp3;base64,' + b64).play()
    } catch (e) { console.error("TTS failed", e) }
  }

  const startRecording = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    const recorder = new MediaRecorder(stream)
    mediaRef.current = recorder
    chunksRef.current = []
    recorder.ondataavailable = (e) => chunksRef.current.push(e.data)
    recorder.onstop = async () => {
      const blob = new Blob(chunksRef.current, { type: 'audio/webm' })
      stream.getTracks().forEach(t => t.stop())
      await handleProcessAudio(blob)
    }
    recorder.start()
    setRecording(true)
  }

  const stopRecording = () => {
    mediaRef.current?.stop()
    setRecording(false)
  }

  const handleProcessAudio = async (blob) => {
    setLoading(true)
    try {
      // 1. Transcribe
      const transcript = await transcribeAudio(blob)
      setTimeline(prev => [...prev, { role: 'student', text: transcript }])
      
      // 2. Submit Answer
      const q = sessionData.questions[currentQIndex]
      await submitAnswer({ session_id: sessionData.sessionId, question_id: q.id, transcript })
      
      const nextIdx = currentQIndex + 1
      
      // 3. Next question or finish
      if (nextIdx < sessionData.questions.length) {
        setCurrentQIndex(nextIdx)
        const nextQ = sessionData.questions[nextIdx]
        setTimeout(() => {
          setTimeline(prev => [...prev, { role: 'examiner', text: nextQ.text }])
          playAudio(nextQ.text)
        }, 1000)
      } else {
        const { data } = await finishViva(sessionData.sessionId)
        setScorecard(data.scorecard)
      }
    } catch (e) {
      alert("Error processing answer: " + e.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex h-screen overflow-hidden">
      {/* Left: Code Editor (Read-only during viva) */}
      <div className="w-1/2 border-r border-gray-800 flex flex-col">
        <div className="p-4 bg-surface border-b border-gray-800 flex justify-between items-center">
          <span className="font-semibold text-gray-300">Your Submission</span>
        </div>
        <div className="flex-1">
          <Editor
            height="100%"
            defaultLanguage="python"
            theme="vs-dark"
            value={sessionData.code}
            options={{ readOnly: true, minimap: { enabled: false }, fontSize: 16 }}
          />
        </div>
      </div>

      {/* Right: AI Interviewer */}
      <div className="w-1/2 flex flex-col bg-background">
        <div className="p-4 bg-surface border-b border-gray-800 flex justify-between items-center">
          <div className="flex items-center gap-3">
            <div className="w-3 h-3 rounded-full bg-red-500 animate-pulse"></div>
            <span className="font-semibold">LIVE VIVA</span>
          </div>
          <span className="text-sm text-gray-400">{sessionData.name}</span>
        </div>

        {/* Transcript Area */}
        <div className="flex-1 overflow-y-auto p-6 space-y-6">
          {timeline.map((msg, i) => (
            <div key={i} className={`flex ${msg.role === 'examiner' ? 'justify-start' : 'justify-end'}`}>
              <div className={`max-w-[80%] p-4 rounded-xl text-sm leading-relaxed
                ${msg.role === 'examiner' ? 'bg-surface border border-gray-800 text-gray-200' : 'bg-primary text-white'}`}>
                <span className="block text-xs opacity-50 mb-1 font-bold uppercase">
                  {msg.role === 'examiner' ? 'AI Examiner' : 'You'}
                </span>
                {msg.text}
              </div>
            </div>
          ))}
          {loading && (
            <div className="flex justify-end">
              <div className="bg-surface border border-gray-800 p-4 rounded-xl flex items-center gap-2 text-gray-400 text-sm">
                <Loader2 className="animate-spin" size={16}/> Processing your answer...
              </div>
            </div>
          )}
        </div>

                {/* Controls / Scorecard */}
        <div className="p-6 bg-surface border-t border-gray-800">
          {scorecard ? (
            <div className="bg-background border border-gray-700 rounded-xl p-6 text-center">
              <h3 className="text-xl font-bold text-green-400 mb-2">Viva Completed!</h3>
              <p className="text-sm text-gray-400 mb-4">Your diagnostic report is ready.</p>
              <div className="flex gap-4 justify-center">
                <a href={`/api/report/${sessionData.sessionId}`} target="_blank" rel="noreferrer"
                   className="flex items-center gap-2 bg-primary hover:bg-indigo-500 px-6 py-3 rounded-lg font-medium transition-all">
                  <Download size={18} /> Download PDF Report
                </a>
                <button onClick={onHome} className="px-6 py-3 rounded-lg border border-gray-700 hover:bg-gray-800">
                  Return Home
                </button>
              </div>
            </div>
          ) : (
            // THIS IS THE NEW SECTION
            <div className="flex flex-col items-center gap-4">
              {/* The Manual Play Button */}
              <button 
                onClick={() => {
                  const lastExaminerMsg = [...timeline].reverse().find(m => m.role === 'examiner');
                  if (lastExaminerMsg) playAudio(lastExaminerMsg.text);
                }}
                className="flex items-center gap-2 text-sm text-primary hover:text-indigo-400 font-medium bg-primary/10 px-4 py-2 rounded-lg transition-all"
              >
                🔊 Play Latest Question Out Loud
              </button>

              {/* The Record Button */}
              <button
                onClick={recording ? stopRecording : startRecording}
                disabled={loading}
                className={`flex items-center gap-3 px-8 py-4 rounded-full font-bold text-lg transition-all shadow-lg
                  ${recording ? 'bg-red-500 hover:bg-red-600 animate-pulse' : 'bg-surface border border-gray-700 hover:border-primary text-white'}
                  disabled:opacity-50`}
              >
                {recording ? <><Square size={24}/> Stop & Submit Answer</> : <><Mic size={24} className="text-primary"/> Record Answer</>}
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}