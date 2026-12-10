import { Terminal, Shield, Zap, ChevronRight } from 'lucide-react'

export default function LandingPage({ onStart }) {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen px-4 text-center">
      <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-surface border border-gray-800 text-sm mb-8">
        <span className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span>
        AI Engine Online
      </div>

      <h1 className="text-6xl md:text-7xl font-extrabold tracking-tight mb-6 bg-gradient-to-r from-white via-gray-200 to-gray-500 bg-clip-text text-transparent">
        The OS for <br /> Socratic Code Vivas
      </h1>
      
      <p className="text-xl text-gray-400 max-w-2xl mb-10">
        Deploy autonomous AI examiners that read your Abstract Syntax Tree, 
        generate edge-case questions, and score your verbal explanations.
      </p>

              <div className="flex gap-4">
        {/* STUDENT BUTTON */}
        <button 
          onClick={onStart} // <--- This calls onStart from App.jsx
          className="flex items-center gap-2 bg-primary hover:bg-indigo-500 text-white px-8 py-4 rounded-lg font-semibold text-lg transition-all shadow-[0_0_20px_rgba(99,102,241,0.4)]"
        >
          Start Viva (Student) <ChevronRight size={20} />
        </button>

        {/* ADMIN BUTTON */}
        <button 
          onClick={() => window.location.href = '/admin'}
          className="flex items-center gap-2 bg-surface border border-gray-700 hover:border-primary text-white px-8 py-4 rounded-lg font-semibold text-lg transition-all"
        >
          Admin Portal
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-4xl mt-20 text-left">
        {[
          { icon: <Terminal className="text-primary" />, title: "AST Analysis", desc: "Extracts cyclomatic complexity and recursion directly from your code." },
          { icon: <Zap className="text-accent" />, title: "Voice-Driven", desc: "Whisper STT and Neural TTS create a hands-free live interview." },
          { icon: <Shield className="text-green-500" />, title: "Provenance Engine", desc: "Flags AI-assisted plagiarism by comparing verbal depth to code complexity." }
        ].map((f, i) => (
          <div key={i} className="p-6 bg-surface border border-gray-800 rounded-xl">
            <div className="mb-4">{f.icon}</div>
            <h3 className="text-lg font-bold mb-2">{f.title}</h3>
            <p className="text-sm text-gray-400">{f.desc}</p>
          </div>
        ))}
      </div>
    </div>
  )
}