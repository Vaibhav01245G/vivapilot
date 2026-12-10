import axios from 'axios'

// If we are in production (deployed), use the relative path.
// If we are in local development, use localhost:8000.
const baseURL = import.meta.env.PROD ? '/api' : 'http://localhost:8000/api'

const API = axios.create({ baseURL })

export const submitCode = (payload) => API.post('/submit', payload)
export const startViva = (submissionId) => API.post(`/viva/start/${submissionId}`)
export const submitAnswer = (payload) => API.post('/viva/answer', payload)
export const finishViva = (sessionId) => API.post(`/viva/finish/${sessionId}`)
export const getTTS = async (text) => {
  const form = new FormData()
  form.append('text', text)
  const { data } = await API.post('/viva/tts', form)
  return data.audio_b64
}
export const transcribeAudio = async (blob) => {
  const form = new FormData()
  form.append('audio', blob, 'recording.webm')
  const { data } = await API.post('/viva/transcribe', form)
  return data.transcript
}
export const reportUrl = (sessionId) => `/api/report/${sessionId}`