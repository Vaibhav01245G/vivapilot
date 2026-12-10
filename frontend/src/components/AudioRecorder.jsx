import { useRef, useState } from 'react'
import { Mic, Square } from 'lucide-react'

export default function AudioRecorder({ onRecorded, disabled }) {
  const mediaRef = useRef(null)
  const chunksRef = useRef([])
  const [recording, setRecording] = useState(false)

  const start = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    const recorder = new MediaRecorder(stream)
    mediaRef.current = recorder
    chunksRef.current = []
    recorder.ondataavailable = (e) => chunksRef.current.push(e.data)
    recorder.onstop = () => {
      const blob = new Blob(chunksRef.current, { type: 'audio/webm' })
      onRecorded(blob)
      stream.getTracks().forEach(t => t.stop())
    }
    recorder.start()
    setRecording(true)
  }

  const stop = () => {
    mediaRef.current?.stop()
    setRecording(false)
  }

  return (
    <button
      onClick={recording ? stop : start}
      disabled={disabled}
      className={`flex items-center gap-2 px-4 py-2 rounded-lg font-medium text-white
        ${recording ? 'bg-red-600' : 'bg-blue-600 hover:bg-blue-700'}
        disabled:opacity-50`}
    >
      {recording ? <><Square size={16}/> Stop & Submit</> : <><Mic size={16}/> Record Answer</>}
    </button>
  )
}